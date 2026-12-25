"""Confere marcação e sequência do PDF; não substitui um leitor de tela."""
import collections
import hashlib
import json
import re
import statistics
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, IndirectObject, NumberObject

pdf = Path(sys.argv[1])
reader = PdfReader(pdf)
page_number = {p.indirect_reference.idnum: i + 1 for i, p in enumerate(reader.pages)}
roles = collections.Counter()
references = []
figures = []
formulas = []
visited = set()
elements = []


def walk(obj, page=None):
    if isinstance(obj, IndirectObject):
        assert obj.idnum not in visited, f"Elemento estrutural repetido: {obj.idnum}"
        visited.add(obj.idnum)
        obj = obj.get_object()
    if isinstance(obj, ArrayObject):
        for child in obj:
            walk(child, page)
    elif isinstance(obj, NumberObject):
        assert page is not None, "MCID sem página"
        references.append((page, int(obj)))
    elif isinstance(obj, DictionaryObject):
        if "/Pg" in obj:
            page = page_number[obj.raw_get("/Pg").idnum]
        if obj.get("/Type") == "/MCR":
            assert page is not None
            references.append((page, int(obj["/MCID"])))
            return
        if obj.get("/Type") == "/OBJR":
            return  # Anotações de links não são segmentos de texto.
        role = str(obj.get("/S", ""))
        roles[role] += 1
        element = None
        if role in ("/Table", "/TR", "/chapter-heading"):
            element = {"role": role, "object": obj, "start": len(references)}
            elements.append(element)
        if role == "/Figure":
            assert str(obj.get("/Alt", "")).strip(), "Figura sem descrição"
            figures.append(str(obj["/Alt"]))
        if role == "/Formula":
            formulas.append(obj)
        if "/K" in obj:
            walk(obj.raw_get("/K"), page)
        if element is not None:
            element["end"] = len(references)


root = reader.trailer["/Root"]
assert root["/MarkInfo"]["/Marked"] and root["/Lang"] == "pt-BR"
walk(root["/StructTreeRoot"].raw_get("/K"))
assert len(figures) == 60
assert roles["/TH"] > 0 and roles["/Table"] > 0
assert roles["/chapter-heading"] > 0 and roles["/enumerate"] > 0
assert formulas and all("/AF" in f for f in formulas)
mathml_checked = 0
for formula in formulas:
    files = [a.get_object() for a in formula["/AF"]]
    mathml = [a for a in files if str(a.get("/UF", a.get("/F", ""))).endswith(".xml")]
    assert mathml, "Fórmula sem MathML associado"
    for file in mathml:
        element = ET.fromstring(file["/EF"]["/F"].get_data())
        assert element.tag.endswith("math") and len(element), "MathML vazio"
        mathml_checked += 1
assert len(references) == len(set(references)), "MCID repetido na árvore"

def extract_page(page, number):
    segments = collections.defaultdict(str)
    content_ids = set()
    painted_ids = set()
    text_y = collections.defaultdict(list)
    stack = []

    def before(operator, operands, cm, tm):
        if operator in (b"Tj", b"TJ", b"\'", b'"', b"Do", b"S", b"s", b"f", b"f*", b"B", b"B*", b"b", b"b*", b"sh"):
            current = next((v for v in reversed(stack) if v is not None), None)
            if current is not None:
                painted_ids.add((number, current))
        if operator in (b"BDC", b"BMC"):
            value = None
            if operator == b"BDC":
                prop = operands[1]
                if not isinstance(prop, DictionaryObject):
                    prop = page["/Resources"]["/Properties"][prop]
                value = prop.get("/MCID")
                if value is not None:
                    value = int(value)
                    content_ids.add((number, value))
            stack.append(value)
        elif operator == b"EMC":
            stack.pop()

    def text(value, cm, tm, font, size):
        current = next((v for v in reversed(stack) if v is not None), None)
        if current is not None:
            segments[(number, current)] += value
            if value.strip():
                # Coordenada no espaço da página, após as duas transformações.
                text_y[(number, current)].append(tm[4] * cm[1] + tm[5] * cm[3] + cm[5])

    page.extract_text(visitor_operand_before=before, visitor_text=text)
    assert not stack
    return segments, content_ids, painted_ids, text_y


segments = {}
content_ids = set()
painted_ids = set()
text_y = {}
for number, page in enumerate(reader.pages, 1):
    page_segments, page_ids, page_painted, page_y = extract_page(page, number)
    segments.update(page_segments)
    content_ids.update(page_ids)
    painted_ids.update(page_painted)
    text_y.update(page_y)

missing = set(references) - content_ids
unmapped = content_ids - set(references)
assert not missing, f"MCIDs sem conteúdo: {sorted(missing)[:10]}"
assert not unmapped, f"Conteúdo marcado fora da árvore: {sorted(unmapped)[:10]}"
reading_order = [k for k in references if k in painted_ids]
page_regressions = [(a, b) for a, b in zip(reading_order, reading_order[1:]) if a[0] > b[0]]
assert not page_regressions, f"Ordem de leitura retrocede entre páginas: {page_regressions[:5]}"

def element_text(element):
    return " ".join(" ".join(segments.get(k, "") for k in
                             references[element["start"]:element["end"]]).split())


# Só os títulos do miolo, sem aceitar as ocorrências no sumário como evidência.
parts = ["fundamentos", "mecanica", "energia", "gravitacao", "eletricidade_magnetismo",
         "ondas_optica_radiacao", "termologia", "fechamento"]
repository = Path(__file__).resolve().parents[2]
expected_titles = []
for part in parts:
    source = (repository / "src" / "partes" / f"{part}.tex").read_text()
    expected_titles.extend(re.findall(r"\\chapter\{([^}]+)\}", source))
headings = [element_text(e) for e in elements if e["role"] == "/chapter-heading"]
chapter_titles = [title for heading in headings for title in expected_titles if title in heading]
assert chapter_titles == expected_titles, "Capítulos ausentes ou fora de ordem no miolo"

class_map = root["/StructTreeRoot"]["/ClassMap"]
data_tables = 0
presentation_tables = 0
checked_rows = 0
for table in (e for e in elements if e["role"] == "/Table"):
    classes = table["object"].get("/C", [])
    if not isinstance(classes, ArrayObject):
        classes = [classes]
    presentation = any(class_map.get(c, {}).get("/role") == "presentation"
                       for c in classes if isinstance(c, str))
    rows = [e for e in elements if e["role"] == "/TR" and
            table["start"] <= e["start"] and e["end"] <= table["end"]]
    header_counts = []
    for row in rows:
        cells = row["object"]["/K"]
        if isinstance(cells, DictionaryObject):
            cells = [cells]
        header_counts.append(sum(c.get_object().get("/S") == "/TH" for c in cells))
    if presentation:
        assert not any(header_counts), "Tabela com cabeçalhos marcada como apresentação"
        presentation_tables += 1
    else:
        assert header_counts and header_counts[0], "Tabela de dados sem cabeçalho"
        assert not any(header_counts[1:]), "Cabeçalho atribuído a linha de dados"
        data_tables += 1
    # Compara linhas de texto de cada tabela; não ordena fórmulas ou desenhos por y.
    previous = None
    for row in rows:
        positions = collections.defaultdict(list)
        for key in references[row["start"]:row["end"]]:
            ys = text_y.get(key)
            if ys:
                positions[key[0]].extend(ys)
        for page, ys in sorted(positions.items()):
            position = (page, statistics.median(ys))
            if previous and previous[0] == page:
                assert position[1] <= previous[1] + 3, (
                    f"Linhas de tabela invertidas na página {page}: {element_text(row)}")
                checked_rows += 1
            previous = position
assert data_tables == 52 and presentation_tables == 76, "Papéis das tabelas divergem da fonte"

print(json.dumps({
    "pdf": str(pdf),
    "sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
    "paginas": len(reader.pages),
    "idioma": str(root["/Lang"]),
    "mcids_na_arvore": len(references),
    "mcids_no_conteudo": len(content_ids),
    "mcids_com_conteudo_visivel": len(painted_ids),
    "mcids_ausentes": len(missing),
    "mcids_nao_mapeados": len(unmapped),
    "retrocesso_entre_paginas": len(page_regressions),
    "titulos_capitulos_em_ordem": chapter_titles,
    "partes_com_titulos_verificados": parts,
    "tabelas_de_dados": data_tables,
    "tabelas_de_apresentacao": presentation_tables,
    "transicoes_de_linhas_verificadas": checked_rows,
    "figuras_com_descricao": len(figures),
    "formulas_com_arquivo_associado": len(formulas),
    "mathml_validado": mathml_checked,
    "roles": dict(roles),
    "leitor_de_tela_testado": False,
    "limite": "Inspeção estrutural, capítulos e sequência de linhas das tabelas; não verifica toda a ordem interna de cada página, não certifica PDF/UA nem leitura assistiva."
}, ensure_ascii=False, indent=2))

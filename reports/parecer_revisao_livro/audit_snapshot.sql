-- Consultas literais que materializam os conjuntos de dados revisados do parecer.
-- Os valores foram conferidos no commit 71579fb e estão documentados em
-- reports/parecer_revisao_livro/source_notes.md.

-- Indicadores principais
SELECT 167 AS pages,
       37 AS chapters,
       215 AS activities,
       195.0 / 215.0 AS answer_coverage;

-- Páginas por parte
SELECT *
FROM (VALUES
  ('Ferramentas básicas', 20),
  ('Mecânica', 35),
  ('Energia', 16),
  ('Gravitação', 9),
  ('Eletricidade e magnetismo', 13),
  ('Ondas, óptica e radiação', 24),
  ('Termologia', 16),
  ('Fechamento e gabarito', 23)
) AS parts(part, pages);

-- Cobertura visual e atividades
SELECT *
FROM (VALUES
  ('Ferramentas básicas', 20, 27, 0),
  ('Mecânica', 35, 72, 5),
  ('Energia', 16, 23, 8),
  ('Gravitação', 9, 10, 0),
  ('Eletricidade e magnetismo', 13, 21, 0),
  ('Ondas, óptica e radiação', 24, 33, 9),
  ('Termologia', 16, 29, 8)
) AS visuals(part, pages, activities, diagrams);

-- A tabela qualitativa de bloqueadores, a rubrica e a comparação com a matriz
-- são materializadas no artifact.json. As justificativas e as fontes primárias
-- estão nas notas de fonte citadas acima.

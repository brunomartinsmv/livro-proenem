# Auditoria integral da apostila Física Básica

> Registro do estado anterior às correções. Veja [correcoes.md](correcoes.md) e [verificacao_correcao.json](verificacao_correcao.json) para o resultado da implementação de 2026-10-11. As localizações e os hashes abaixo pertencem ao PDF auditado de 170 páginas. Os links abrem o arquivo correspondente no repositório; o número de linha no texto é o da auditoria, anterior às correções.

**Data da auditoria:** 2026-10-10. **Objeto:** edição local identificada como 1.0.1, em `main`, com alterações ainda não publicadas. O PDF auditado tem 170 páginas. As páginas citadas são as posições no PDF atual; a paginação pode mudar na próxima compilação.

A apostila compila e oferece uma base de estudo navegável. Eu corrigiria os sete achados P1 antes de uma nova distribuição. Eles afetam respostas ou explicações físicas. A prioridade seguinte é preparar melhor as operações matemáticas, completar os seis comentários de atividades que faltam e aproximar o treino das leituras de gráficos e circuitos pedidas no ENEM.

Não atribuí uma nota global. A auditoria reúne 30 achados: 7 P1, 20 P2 e 3 P3. P1 significa corrigir antes de distribuir novamente; P2 significa corrigir ou declarar a limitação na próxima revisão didática; P3 significa ajuste editorial ou visual. A prioridade não substitui o tipo do achado: erros, condições omitidas e sugestões de ampliação aparecem identificados separadamente.

## Escopo e método

Li os oito arquivos de partes, o gabarito do miolo, os elementos pré-textuais e a organização de `src/main.tex`. Conferi atividades e respostas, incluindo os cálculos e as condições dos enunciados. Examinei as 170 páginas renderizadas em nove folhas de contato e ampliei páginas de figuras, tabelas e gabarito. `src/capitulos/` foi excluído por ser acervo histórico, conforme `AGENTS.md`. O parecer de agosto foi consultado como registro histórico; este relatório descreve o estado local atual.

As fontes `.tex` não foram editadas nesta auditoria. Já havia mudanças em `CHANGELOG.md`, `src/main.tex`, quatro partes e uma pasta de figuras não rastreada. Houve alterações externas nas figuras durante a leitura; a compilação e as referências finais foram conferidas depois delas. O manifesto em [evidencias.json](evidencias.json) registra o HEAD, os hashes das fontes e do PDF.

A consulta externa usou fontes primárias. Os quatro gabaritos oficiais foram confirmados em documentos do Inep, com identificação de caderno e questão. Parte dos PDFs oficiais e de referência só pôde ser consultada por trechos indexados, porque a recuperação integral falhou no ambiente. Essa falha não prova que os links da apostila estejam quebrados.

## Inventário

| Parte | Capítulos | Diagramas | Itens de atividade | Respostas no gabarito do miolo |
|---|---:|---:|---:|---:|
| Fundamentos | 3 | 0 | 27 | 27 |
| Mecânica | 7 | 5 | 72 | 72 |
| Energia | 4 | 8 | 23 | 23 |
| Gravitação | 3 | 0 | 10 | 10 |
| Eletricidade e magnetismo | 6 | 0 | 21 | 21 |
| Ondas, óptica e radiação | 4 | 10 | 33 | 33 |
| Termologia | 6 | 8 | 29 | 29 |
| Total do conteúdo | 33 | 31 | 215 | 215 |

O fechamento tem mais cinco capítulos. Acrescenta 22 ocorrências de questões e 16 respostas. São 237 ocorrências de atividades e 231 respostas ao contar também o fechamento. Esses números não representam 237 problemas distintos: quatro questões oficiais se repetem. Os 42 itens enumerados brutos de `fechamento.tex` incluem um roteiro e respostas, portanto não devem ser contados como 42 exercícios.

Os 46 blocos de atividades das sete partes correspondem, na ordem e no tamanho, aos 46 blocos de respostas do gabarito. A correspondência foi conferida junto da leitura dos enunciados e das respostas; não é uma garantia automática de correção conceitual.

## Achados priorizados

### A01 · P1 · O gabarito inverte o atrito ao caminhar

**Área:** Mecânica. **Tipo:** Erro conceitual.

A resposta diz que o atrito empurra o pé para trás e que, pela terceira lei, o chão empurra a pessoa para frente. O corpo do capítulo descreve corretamente o pé empurrando o chão para trás e o chão empurrando o pé para frente.

**Efeito no estudo:** O estudante que acertou pela explicação do capítulo pode trocar a direção da força ao conferir a resposta. A frase também coloca a ação e a reação no mesmo corpo.

**Correção proposta:** Explicar que o pé exerce uma força para trás no chão e que o chão exerce atrito estático para frente no pé. Identificar em qual corpo atua cada força.

Localização: [src/partes/gabarito_miolo_atividades.tex:200](../../src/partes/gabarito_miolo_atividades.tex), PDF p. 154; [src/partes/mecanica.tex:522–530](../../src/partes/mecanica.tex), PDF p. 46.

### A02 · P1 · A ordem de grandeza precisa de um critério explícito e de uma resposta corrigida

**Área:** Fundamentos. **Tipo:** Erro pelo critério escolar usual.

O texto diz "potência de 10 mais próxima", sem explicar como comparar as escalas. Para 0,004 m, o gabarito escolhe 10⁻³ m. Pela convenção usual de proximidade logarítmica, a mantissa 4 supera √10 e a ordem é 10⁻² m.

**Efeito no estudo:** A falta do critério permite interpretações diferentes de "mais próxima". Usar apenas o expoente da notação científica produz uma resposta errada sob a convenção escolar usual.

**Correção proposta:** Declarar o critério: para a×10ⁿ, comparar a com √10 ≈ 3,16. Mostrar um exemplo abaixo e outro acima do limite. Ajustar a resposta de 0,004 m para 10⁻² m se essa convenção for adotada.

Localização: [src/partes/fundamentos.tex:392–400](../../src/partes/fundamentos.tex), PDF p. 21; [src/partes/fundamentos.tex:515–516](../../src/partes/fundamentos.tex), PDF p. 24; [src/partes/gabarito_miolo_atividades.tex:60–61](../../src/partes/gabarito_miolo_atividades.tex), PDF p. 151.

Referência: [USP/Univesp, Medidas das grandezas físicas](https://midia.atp.usp.br/plc/plc0016/impressos/plc0016_12.pdf).

### A03 · P1 · A questão Itaipu/chuveiro pede ordem de grandeza, mas oferece razões

**Área:** Fundamentos. **Tipo:** Enunciado incompatível com as alternativas.

A razão 14 000 MW / 7 kW é 2×10⁶. Essa é a alternativa B e a conta do gabarito. A pergunta, porém, pede a ordem de grandeza, que é 10⁶ pelo critério usual. Nenhuma alternativa tem esse formato. O item ainda aparece antes de ensinar ordem de grandeza.

**Efeito no estudo:** O estudante precisa ignorar uma parte do enunciado para marcar a alternativa esperada.

**Correção proposta:** Pedir a razão entre as potências em notação científica. Se o objetivo for ordem de grandeza, trocar as alternativas por potências de dez e deslocar o item para depois da explicação do conceito.

Localização: [src/partes/fundamentos.tex:166–170](../../src/partes/fundamentos.tex), PDF p. 16; [src/partes/gabarito_miolo_atividades.tex:20](../../src/partes/gabarito_miolo_atividades.tex), PDF p. 150.

### A04 · P1 · A questão de aquecimento não permite concluir apenas pelo calor específico

**Área:** Fechamento. **Tipo:** Dados insuficientes.

Dois materiais recebem o mesmo calor e têm variações de temperatura diferentes. A resposta atribui a diferença ao calor específico. O enunciado não informa massas iguais nem exclui mudanças de estado. Pela relação Q=mcΔT, a massa também altera o resultado.

**Efeito no estudo:** A resposta fica indeterminada. Por exemplo, 1 kg e 2 kg de água podem receber o mesmo calor e ter variações de temperatura diferentes sem qualquer diferença de calor específico.

**Correção proposta:** Informar massas iguais e ausência de mudança de estado. Outra opção é perguntar pela capacidade térmica do conjunto, explicando C=mc antes do exercício.

Localização: [src/partes/fechamento.tex:179](../../src/partes/fechamento.tex), PDF p. 149; [src/partes/fechamento.tex:219](../../src/partes/fechamento.tex), PDF p. 165.

### A05 · P1 · A descrição de indução termina na polarização

**Área:** Eletricidade. **Tipo:** Processo incompleto.

O item define indução como reorganização de cargas pela aproximação de um corpo eletrizado. A aproximação, sozinha, separa cargas em um condutor inicialmente neutro, mas não muda sua carga total. O resumo lista indução como transferência de elétrons sem completar o procedimento.

**Efeito no estudo:** O texto confunde distribuição não uniforme de cargas com carga líquida diferente de zero.

**Correção proposta:** Distinguir polarização de eletrização por indução. Mostrar um processo completo com aterramento ou separação de condutores em contato e indicar a ordem de retirada das conexões e do indutor.

Localização: [src/partes/eletricidade_magnetismo.tex:25–30](../../src/partes/eletricidade_magnetismo.tex), PDF p. 91; [src/partes/eletricidade_magnetismo.tex:66–70](../../src/partes/eletricidade_magnetismo.tex), PDF p. 92.

Referência: [OpenStax, Conductors, insulators, and charging by induction](https://openstax.org/books/university-physics-volume-2/pages/5-2-conductors-insulators-and-charging-by-induction).

### A06 · P1 · O rendimento de Carnot depende da razão das temperaturas

**Área:** Termologia. **Tipo:** Generalização incorreta.

O texto associa uma diferença maior entre temperaturas a um rendimento teórico maior. Isso não vale sem manter uma das temperaturas fixa. Com temperaturas em kelvin, η=1−T_f/T_q. Entre 300 K e 600 K, η=50%; entre 600 K e 1000 K, η=40%, embora a diferença tenha aumentado de 300 K para 400 K.

**Efeito no estudo:** O estudante pode comparar máquinas térmicas pela diferença das temperaturas e inverter a conclusão.

**Correção proposta:** Dizer que elevar a temperatura quente com a fria fixa, ou baixar a fria com a quente fixa, aumenta o limite de rendimento. Se houver cálculo, introduzir a razão das temperaturas absolutas com um exemplo.

Localização: [src/partes/termologia.tex:408–412](../../src/partes/termologia.tex), PDF p. 138.

Referência: [OpenStax, The Carnot cycle](https://openstax.org/books/university-physics-volume-2/pages/4-5-the-carnot-cycle).

### A07 · P1 · O limite das máquinas térmicas é explicado apenas por perdas reais

**Área:** Energia. **Tipo:** Explicação causal insuficiente.

A passagem atribui o rendimento abaixo de 100% a aquecimento, som, deformações e outras dispersões. Mesmo uma máquina térmica cíclica reversível entre fontes a temperaturas positivas precisa rejeitar calor à fonte fria. O capítulo de Termologia já apresenta essa rejeição.

**Efeito no estudo:** A explicação sugere que eliminar atrito e outras perdas permitiria converter todo o calor recebido em trabalho em um ciclo.

**Correção proposta:** Distinguir o calor obrigatoriamente rejeitado, imposto pela segunda lei, das perdas adicionais de uma máquina real. Remeter ao capítulo de Termologia e evitar "bem abaixo" sem uma condição ou um número.

Localização: [src/partes/energia.tex:438–440](../../src/partes/energia.tex), PDF p. 78; [src/partes/termologia.tex:380–394](../../src/partes/termologia.tex), PDF p. 137.

Referência: [OpenStax, The Carnot cycle](https://openstax.org/books/university-physics-volume-2/pages/4-5-the-carnot-cycle).

### A08 · P2 · Diminuir quando a outra grandeza aumenta não define proporção inversa

**Área:** Fundamentos. **Tipo:** Definição incompleta.

A definição de proporção inversa exige apenas sentidos opostos de variação. A relação f=1/T é um exemplo válido, mas não corrige a definição. Em y=10−x, y diminui quando x aumenta e não há proporcionalidade inversa.

**Efeito no estudo:** O estudante pode classificar qualquer relação decrescente como inversamente proporcional.

**Correção proposta:** Dizer que o produto das duas grandezas permanece constante. Mostrar que dobrar uma reduz a outra à metade e contrastar com uma relação decrescente que não tem produto constante.

Localização: [src/partes/fundamentos.tex:749–759](../../src/partes/fundamentos.tex), PDF p. 30.

### A09 · P2 · O cálculo de aceleração média aparece antes de ser ensinado

**Área:** Mecânica. **Tipo:** Lacuna de progressão.

A seção define aceleração qualitativamente e passa direto para v=v₀+at. A atividade pede o valor da aceleração a partir de velocidades e tempo; o gabarito introduz a divisão Δv/Δt. A fórmula explícita de aceleração média aparece só na lista final.

**Efeito no estudo:** Uma etapa necessária do raciocínio fica escondida no gabarito, contrariando a progressão prevista para o primeiro contato com Física.

**Correção proposta:** Apresentar a_m=Δv/Δt, explicar a unidade m/s² e resolver um exemplo curto antes das equações do MRUV. Depois relacionar aceleração média e constante nesse caso.

Localização: [src/partes/mecanica.tex:192–214](../../src/partes/mecanica.tex), PDF p. 37; [src/partes/mecanica.tex:299–305](../../src/partes/mecanica.tex), PDF p. 39; [src/partes/gabarito_miolo_atividades.tex:123](../../src/partes/gabarito_miolo_atividades.tex), PDF p. 152; [src/partes/fechamento.tex:71](../../src/partes/fechamento.tex), PDF p. 145.

### A10 · P2 · Há símbolos e operações sem preparação suficiente

**Área:** Progressão didática. **Tipo:** Pré-requisitos não explicitados.

O deslocamento 3 m/4 m usa raiz quadrada e uma relação de triângulo retângulo sem nomear ou retomar o teorema. O trabalho oblíquo usa cosθ sem explicar como obter o cosseno. A densidade entra em p=dgh sem definição massa/volume. Ω aparece no exemplo de Ohm sem apresentação do nome e da unidade. Fundamentos usa frequência e período antes da definição física desses conceitos.

**Efeito no estudo:** Esses saltos acumulam dificuldade matemática e física para o público definido no AGENTS.md.

**Correção proposta:** Acrescentar apoios curtos no ponto de uso: desenho do triângulo, significado de cosθ como projeção com valores necessários fornecidos, densidade como massa por volume, ohm e pascal com unidades, frequência/período com uma oscilação concreta. Não pressupor uma revisão prévia de matemática.

Localização: [src/partes/fundamentos.tex:692–707](../../src/partes/fundamentos.tex), PDF p. 29; [src/partes/fundamentos.tex:753–759](../../src/partes/fundamentos.tex), PDF p. 30; [src/partes/energia.tex:32–48](../../src/partes/energia.tex), PDF p. 67; [src/partes/mecanica.tex:1002–1011](../../src/partes/mecanica.tex), PDF p. 61; [src/partes/eletricidade_magnetismo.tex:168–188](../../src/partes/eletricidade_magnetismo.tex), PDF p. 95.

### A11 · P2 · Exemplos de velocidade precisam declarar trajetória e sentido

**Área:** Fundamentos e Mecânica. **Tipo:** Hipóteses não explicitadas.

A velocidade média é definida por deslocamento/tempo, mas alguns exemplos e exercícios informam só o comprimento percorrido. O exemplo de MRU na avenida Miguel Sutil cita velocímetro constante sem explicitar trecho retilíneo. Distância e deslocamento só coincidem, em módulo, no percurso retilíneo sem inversão de sentido.

**Efeito no estudo:** O leitor pode concluir que velocidade constante equivale a rapidez constante em qualquer trajetória, ou que distância sempre substitui deslocamento.

**Correção proposta:** Indicar trajetória retilínea e ausência de retorno nos exemplos numéricos que usam distância. Diferenciar rapidez média de velocidade média em um exemplo de ida e volta. No MRU, declarar o trecho retilíneo.

Localização: [src/partes/fundamentos.tex:459–474](../../src/partes/fundamentos.tex), PDF p. 23; [src/partes/mecanica.tex:66–80](../../src/partes/mecanica.tex), PDF p. 34; [src/partes/mecanica.tex:97–103](../../src/partes/mecanica.tex), PDF p. 35; [src/partes/mecanica.tex:179–181](../../src/partes/mecanica.tex), PDF p. 36.

### A12 · P2 · A área no gráfico v×t precisa considerar o sinal

**Área:** Gráficos. **Tipo:** Condição omitida.

Fundamentos e Cinemática dizem que a área entre a curva e o eixo do tempo representa o deslocamento. Todos os exemplos desenhados têm velocidade positiva. Com velocidade negativa, a área geométrica é positiva, mas sua contribuição para o deslocamento é negativa.

**Efeito no estudo:** O procedimento aprendido não resolve corretamente um gráfico com retorno ou mudança de sentido.

**Correção proposta:** Usar "área com sinal" ou "soma algébrica das áreas". Incluir um gráfico que atravesse o eixo e separar deslocamento de distância percorrida. No gráfico força×deslocamento, declarar a componente da força na direção do deslocamento.

Localização: [src/partes/fundamentos.tex:621–631](../../src/partes/fundamentos.tex), PDF p. 27; [src/partes/mecanica.tex:136–173](../../src/partes/mecanica.tex), PDF p. 36; [src/partes/mecanica.tex:266–282](../../src/partes/mecanica.tex), PDF p. 39; [src/partes/energia.tex:88](../../src/partes/energia.tex), PDF p. 68.

### A13 · P2 · A fórmula de impulso precisa dizer força constante ou média

**Área:** Mecânica. **Tipo:** Condição omitida.

I=FΔt é apresentado com F como "força aplicada", sem condição de constância ou indicação de média. Logo depois o texto discute colisões, nas quais a força varia durante o contato. A relação I=ΔQ também precisa se referir ao impulso resultante sobre o corpo.

**Efeito no estudo:** O estudante pode multiplicar um valor instantâneo ou uma força isolada pelo intervalo inteiro.

**Correção proposta:** Para a apresentação inicial, usar força constante. Na aplicação a colisões, escrever força média e explicitar que a variação da quantidade de movimento corresponde ao impulso da força resultante.

Localização: [src/partes/mecanica.tex:695–716](../../src/partes/mecanica.tex), PDF p. 51, 52.

### A14 · P2 · A pressão da coluna de líquido é confundida com a pressão total

**Área:** Mecânica. **Tipo:** Condição omitida.

A seção escreve p=dgh como pressão hidrostática sem indicar se p é o acréscimo devido à coluna ou a pressão total. Em um recipiente aberto, a pressão na superfície não é zero.

**Efeito no estudo:** Usar h=0 leva a uma pressão total nula, embora exista pressão atmosférica na superfície.

**Correção proposta:** Definir Δp=ρgh como aumento em relação à superfície. Se for necessária a pressão total, apresentar p=p_superfície+ρgh e um exemplo simples.

Localização: [src/partes/mecanica.tex:996–1014](../../src/partes/mecanica.tex), PDF p. 61.

### A15 · P2 · Ausência de atrito não basta para conservar energia mecânica

**Área:** Energia. **Tipo:** Condição omitida.

A conservação é associada à ausência de atrito e resistência do ar. Um motor pode fornecer trabalho a um carrinho sem atrito e aumentar sua energia mecânica.

**Efeito no estudo:** A regra pode ser aplicada a sistemas que recebem ou entregam energia por outras forças.

**Correção proposta:** Delimitar o sistema e dizer que a conservação usada nos exemplos exige apenas forças conservativas, ou trabalho nulo das demais forças. Usar a queda livre como caso inicial e um motor como contraste.

Localização: [src/partes/energia.tex:299–313](../../src/partes/energia.tex), PDF p. 74.

### A16 · P2 · O exemplo de painel solar mistura mecanismos fotoelétricos

**Área:** Ondas e radiação. **Tipo:** Distinção necessária.

A seção define efeito fotoelétrico como arrancar elétrons do material, ilustra elétrons saindo de um metal e lista painéis solares como aplicação direta. Uma célula fotovoltaica usual gera e separa portadores no semicondutor para produzir corrente no circuito; a explicação não exige ejeção de elétrons para fora da célula.

**Efeito no estudo:** O estudante pode imaginar que o painel funciona como o metal emissor do desenho.

**Correção proposta:** Distinguir o efeito fotoelétrico externo ilustrado do funcionamento fotovoltaico. Manter o elo comum da interação luz/matéria, mas explicar em poucas frases o movimento de cargas dentro do dispositivo e no circuito.

Localização: [src/partes/ondas_optica_radiacao.tex:665–685](../../src/partes/ondas_optica_radiacao.tex), PDF p. 121.

Referência: [OpenStax, Photoelectric effect](https://openstax.org/books/university-physics-volume-3/pages/6-2-photoelectric-effect), [U.S. Department of Energy, Solar photovoltaic cell basics](https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics).

### A17 · P2 · O resumo de refração perde a ressalva do corpo do texto

**Área:** Óptica. **Tipo:** Contradição interna.

O resumo define refração como desvio da luz ao mudar de meio. O corpo apresenta a mudança de velocidade e admite que a direção pode mudar. Na incidência perpendicular à interface, há mudança de velocidade sem desvio da direção.

**Efeito no estudo:** O resumo, usado na revisão, reforça uma definição mais restrita que a explicação do capítulo.

**Correção proposta:** Definir refração pela mudança de velocidade ao atravessar meios e dizer que o desvio pode ocorrer. Mostrar a incidência perpendicular como caso sem desvio.

Localização: [src/partes/ondas_optica_radiacao.tex:192–198](../../src/partes/ondas_optica_radiacao.tex), PDF p. 108; [src/partes/ondas_optica_radiacao.tex:387–397](../../src/partes/ondas_optica_radiacao.tex), PDF p. 114; [src/partes/ondas_optica_radiacao.tex:460–466](../../src/partes/ondas_optica_radiacao.tex), PDF p. 116.

### A18 · P2 · Calor latente precisa ser definido como propriedade por unidade de massa

**Área:** Termologia. **Tipo:** Definição e linguagem imprecisas.

Em Q=mL, L é apresentado apenas como "calor latente", sem definição por unidade de massa nem unidade. O gabarito diz que a energia "vira calor latente". O resumo associa mudança de estado a temperatura constante sem delimitar o caso idealizado.

**Efeito no estudo:** Misturam-se energia transferida Q e propriedade específica L. O leitor também pode generalizar o patamar de temperatura a qualquer material e condição.

**Correção proposta:** Definir L como energia por unidade de massa para a mudança de estado, em J/kg ou outra unidade coerente. Dizer que a energia recebida é usada na mudança de estado. Ao explicar o patamar, usar substância pura e pressão constante.

Localização: [src/partes/termologia.tex:216–224](../../src/partes/termologia.tex), PDF p. 132; [src/partes/termologia.tex:255–260](../../src/partes/termologia.tex), PDF p. 133; [src/partes/gabarito_miolo_atividades.tex:625–627](../../src/partes/gabarito_miolo_atividades.tex), PDF p. 162.

### A19 · P2 · Seis atividades do fechamento não têm resposta orientadora

**Área:** Gabaritos. **Tipo:** Cobertura incompleta.

Os 215 itens das sete partes de conteúdo têm respostas, com correspondência dos 46 blocos enumerados. O fechamento acrescenta 22 questões: 3 na revisão por competências, 3 na lista de fórmulas, 4 oficiais adaptadas e 12 integradoras. Os seis primeiros itens não recebem comentários no gabarito.

**Efeito no estudo:** A cobertura completa do miolo não significa cobertura completa de todas as atividades da apostila. Nas perguntas abertas, o estudante não tem critérios para conferir a própria resposta.

**Correção proposta:** Adicionar respostas orientadoras para os dois blocos de três atividades, indicando exemplos válidos e o raciocínio mínimo esperado. Evitar tratar respostas abertas como uma única frase obrigatória.

Localização: [src/partes/fechamento.tex:49–55](../../src/partes/fechamento.tex), PDF p. 144; [src/partes/fechamento.tex:114–120](../../src/partes/fechamento.tex), PDF p. 146; [src/partes/fechamento.tex:197–232](../../src/partes/fechamento.tex), PDF p. 165.

### A20 · P2 · O gabarito renumera capítulos já numerados no livro

**Área:** Navegação. **Tipo:** Consulta ambígua.

O capítulo 4, Cinemática, reaparece no gabarito como "Capítulo 1". O mesmo reinício ocorre nas outras partes. A numeração hierárquica longa do gabarito não resolve a correspondência com os capítulos de origem.

**Efeito no estudo:** A busca por número de capítulo leva a títulos diferentes. O estudante ainda precisa percorrer várias páginas para encontrar um bloco de respostas.

**Correção proposta:** Usar os números globais com referências LaTeX, títulos consistentes e links de ida e volta. Criar um índice curto do gabarito por capítulo e identificar cada bloco quando houver várias atividades no mesmo capítulo.

Localização: [src/partes/gabarito_miolo_atividades.tex:88](../../src/partes/gabarito_miolo_atividades.tex), PDF p. 152; [src/partes/gabarito_miolo_atividades.tex:301](../../src/partes/gabarito_miolo_atividades.tex), PDF p. 156; [src/partes/gabarito_miolo_atividades.tex:411](../../src/partes/gabarito_miolo_atividades.tex), PDF p. 158.

### A21 · P2 · As 31 figuras se concentram em poucas partes

**Área:** Recursos visuais. **Tipo:** Lacuna didática.

Há 5 diagramas em Cinemática, 8 em Energia, 10 em Ondas/Óptica/Radiação e 8 em Termologia. Fundamentos, Gravitação e Eletricidade não têm diagramas. O capítulo chamado "Leis de Newton e diagramas de forças" explica o desenho de forças, mas não apresenta um desenho.

**Efeito no estudo:** O leitor iniciante precisa imaginar sozinho vetores, forças, circuitos e órbitas. A existência de muitas figuras no livro não cobre essas necessidades.

**Correção proposta:** Priorizar diagramas de corpo livre com um exemplo resolvido, circuitos simples e associações série/paralelo, vetores/componentes e órbita com foco. Em Óptica, acrescentar raios e distinguir imagens reais e virtuais antes de ampliar a quantidade de ilustrações de radiação.

Localização: [src/partes/mecanica.tex:532–547](../../src/partes/mecanica.tex), PDF p. 46, 47; [src/partes/eletricidade_magnetismo.tex:211–238](../../src/partes/eletricidade_magnetismo.tex), PDF p. 97; [src/partes/fundamentos.tex:692–707](../../src/partes/fundamentos.tex), PDF p. 29; [src/partes/gravitacao.tex:107–131](../../src/partes/gravitacao.tex), PDF p. 86.

### A22 · P2 · Ler gráficos e tabelas é ensinado, mas pouco exercitado com dados reais

**Área:** Atividades. **Tipo:** Desalinhamento entre ensino e treino.

A apostila explica eixos, inclinação e área. As atividades perguntam verbalmente o que esses elementos significam, mas não entregam gráficos numéricos para o estudante ler. A questão integradora que menciona uma tabela não fornece a tabela.

**Efeito no estudo:** O treino permanece em lembrar definições e substituir valores. Faltam oportunidades de extrair dados, comparar intervalos e justificar uma leitura visual.

**Correção proposta:** Adicionar exercícios com gráfico v×t contendo trechos positivos e negativos, tabela de consumo elétrico, curva de aquecimento e gráfico de meia-vida. Começar com identificação de eixos, depois leitura numérica e interpretação.

Localização: [src/partes/fundamentos.tex:761–770](../../src/partes/fundamentos.tex), PDF p. 30; [src/partes/mecanica.tex:299–305](../../src/partes/mecanica.tex), PDF p. 39; [src/partes/fechamento.tex:175–190](../../src/partes/fechamento.tex), PDF p. 149.

### A23 · P2 · A tabela de cobertura usa categorias amplas demais

**Área:** Cobertura ENEM. **Tipo:** Rastreabilidade insuficiente.

Linhas marcadas como "coberto" agrupam vários objetos, embora alguns só tenham tratamento qualitativo ou não sejam desenvolvidos. Exemplos: Lei de Coulomb quantitativa, resistência equivalente, propriedades gráficas de circuitos e imagens reais/virtuais. A linha de Universo diz que origem e evolução são "apenas mencionadas", mas o capítulo trata de geocentrismo, heliocentrismo e marés, sem desenvolver origem/evolução. A contracapa cita uma matriz "para 2026" sem identificar uma edição oficial datada.

**Efeito no estudo:** O professor não consegue usar a tabela como inventário preciso do que foi ensinado e exercitado. O leitor pode confundir seleção para um curso curto com cobertura completa dos objetos.

**Correção proposta:** Desagregar os objetos relevantes, distinguindo explicação qualitativa, cálculo e atividade. Marcar as lacunas deliberadas sem exigir que todas sejam preenchidas. Identificar documento e data de consulta da matriz; descrever 2026 como ano da apostila se não houver edição específica da matriz comprovada.

Localização: [src/partes/fechamento.tex:236–277](../../src/partes/fechamento.tex), PDF p. 166, 167, 168; [src/partes/gravitacao.tex:150–190](../../src/partes/gravitacao.tex), PDF p. 88, 89; [src/pre-textuais/contracapa.tex:12](../../src/pre-textuais/contracapa.tex), PDF p. 2.

Referência: [Inep, Fundamentação das matrizes de avaliação da educação básica](https://download.inep.gov.br/publicacoes/institucionais/avaliacoes_e_exames_da_educacao_basica/fundamentacao_das_matrizes_de_avaliacao_da_educacao_basica_estudos_e_propostas.pdf).

### A24 · P2 · As adaptações precisam de uma etapa de prática independente

**Área:** Atividades ENEM. **Tipo:** Treino simplificado.

Os quatro itens oficiais são repetidos no miolo e no fechamento. Itaipu fornece a potência teórica de 817 MW e transforma a resolução em subtração. O iglu explicita água líquida, e uma versão da questão da sirene já indica som mais agudo. As adaptações preservam as respostas, mas reduzem a demanda de interpretação.

**Efeito no estudo:** A repetição não oferece quatro novos problemas independentes. Acertar as versões guiadas não comprova domínio da questão original.

**Correção proposta:** Manter uma versão guiada no capítulo e usar no fechamento uma versão com menor apoio, ou uma questão própria equivalente com outros dados. Informar quais etapas foram simplificadas. Não retirar apoios de vocabulário necessários ao público.

Localização: [src/partes/fechamento.tex:125–164](../../src/partes/fechamento.tex), PDF p. 147, 148; [src/partes/ondas_optica_radiacao.tex:244–254](../../src/partes/ondas_optica_radiacao.tex), PDF p. 110; [src/partes/energia.tex:143–149](../../src/partes/energia.tex), PDF p. 70.

Referência: [Enem 2016, caderno 1 azul, questão 47](https://download.inep.gov.br/educacao_basica/enem/provas/2016/CAD_ENEM_2016_DIA_1_01_AZUL.pdf), [Enem 2024, caderno 8 ampliado, questão 109](https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D2_CD8_ampliada.pdf), [Enem 2024, caderno 7, questão 122](https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D2_CD7.pdf).

### A25 · P2 · O PDF não tem marcação estrutural

**Área:** Acessibilidade. **Tipo:** Limitação técnica confirmada.

pdfinfo informa "Tagged: no". A inspeção dos objetos não encontrou StructTreeRoot. Há texto extraível, metadados e links, mas isso não constitui marcação semântica de títulos, listas, tabelas e figuras.

**Efeito no estudo:** A ordem e a função dos elementos não ficam explicitadas para tecnologias assistivas. Não foi realizado teste com leitor de tela, portanto não se afirma que toda leitura falha nem que a extração de texto garante acessibilidade.

**Correção proposta:** Planejar geração de PDF marcado com uma ferramenta/cadeia compatível, testar a ordem de leitura e fornecer descrições textuais dos diagramas. Fazer uma revisão com leitor de tela antes de declarar acessibilidade.

Localização: [src/main.tex:1–103](../../src/main.tex).

### A26 · P2 · Faltam dados de origem de dois exercícios e da citação literária

**Área:** Fontes. **Tipo:** Proveniência não confirmada.

Os itens Unesp e PUC-Rio têm apenas o nome da instituição. A citação de Monte Cristo identifica autor e obra, mas não edição, tradução, página ou fonte audiovisual. O registro final repete essa atribuição sem permitir conferir a redação.

**Efeito no estudo:** Não é possível verificar se o trecho literário corresponde à tradução indicada ou a outra adaptação, nem localizar as questões em documentos originais. Esta auditoria não concluiu que a citação é falsa.

**Correção proposta:** Registrar ano, prova, questão e documento dos dois exercícios, ou tratá-los como questões próprias após verificar a procedência. Para a citação, localizar a fonte exata, identificar tradução/edição ou adaptação e distinguir citação literal de paráfrase.

Localização: [src/partes/fundamentos.tex:153–159](../../src/partes/fundamentos.tex), PDF p. 15, 16; [src/pre-textuais/prefacio.tex:9–19](../../src/pre-textuais/prefacio.tex), PDF p. 4; [src/partes/fechamento.tex:304](../../src/partes/fechamento.tex), PDF p. 170.

### A27 · P2 · A declaração de licença não distingue materiais de terceiros

**Área:** Créditos. **Tipo:** Escopo editorial impreciso.

A página de direitos diz que "todo o conteúdo" está sob CC BY-NC-ND 4.0, enquanto a apostila inclui questões adaptadas de provas e uma citação atribuída a outro autor. A orientação da Creative Commons recomenda marcar materiais de terceiros que não estejam sujeitos aos mesmos termos.

**Efeito no estudo:** A declaração pode levar o leitor a entender que os autores licenciam direitos que não são seus. Não foi feita uma determinação jurídica sobre cada item.

**Correção proposta:** Delimitar a licença da contribuição autoral e identificar as exceções e fontes de terceiros. Conferir a situação de cada material antes de afirmar permissão de redistribuição. A escolha de manter ou mudar ND cabe aos autores; não é uma correção automática desta auditoria.

Localização: [src/pre-textuais/direitos-autorais.tex:10–13](../../src/pre-textuais/direitos-autorais.tex), PDF p. 3; [src/partes/fechamento.tex:282–304](../../src/partes/fechamento.tex), PDF p. 169, 170.

Referência: [Creative Commons, Marking third party content](https://wiki.creativecommons.org/wiki/Marking/Creators/Marking_third_party_content).

### A28 · P3 · As tabelas de cobertura usam letras pequenas

**Área:** Diagramação. **Tipo:** Legibilidade escolar.

As duas tabelas de cobertura usam scriptsize. Nas páginas 167 e 168, a leitura ampliada confirma texto menor que o corpo da apostila. Não foi observado corte nessas tabelas.

**Efeito no estudo:** A informação cabe na página, mas exige mais esforço de leitura, especialmente em impressão A4 ou cópia.

**Correção proposta:** Distribuir a tabela em mais páginas ou em blocos por área, reduzir texto repetido e usar tamanho de fonte próximo ao corpo. Conferir uma impressão em tamanho real.

Localização: [src/partes/fechamento.tex:249–279](../../src/partes/fechamento.tex), PDF p. 167, 168.

### A29 · P3 · O esquema do carrinho enfraquece a comparação de alturas

**Área:** Figuras. **Tipo:** Ambiguidade visual.

Os carrinhos 1 e 3 ficam em alturas próximas, 1,75 e 1,60 nas coordenadas do desenho. Os rótulos atribuem "E_p alto" ao primeiro e "E_p baixo" ao terceiro.

**Efeito no estudo:** A diferença visual não sustenta uma oposição clara entre alto e baixo. O esquema não tem escala declarada, portanto não se trata de um erro numérico de energia.

**Correção proposta:** Separar mais as alturas ou trocar os rótulos por uma comparação relativa coerente com o desenho. Manter explícito o nível de referência de energia potencial.

Localização: [src/partes/energia.tex:348–361](../../src/partes/energia.tex), PDF p. 75.

### A30 · P3 · Há pequenas inconsistências de escrita e unidades

**Área:** Notação e revisão. **Tipo:** Revisão editorial.

O item Unesp usa 2.40 minutos, enquanto o restante adota vírgula decimal. O gabarito escreve "electromagnético". Muitas unidades aparecem em modo matemático itálico, com aspecto de variável. A ponte para movimento em duas dimensões promete um tratamento completo posterior que não aparece nesta edição.

**Efeito no estudo:** A notação perde consistência e a promessa cria uma expectativa não cumprida. São ajustes menores do que os erros conceituais.

**Correção proposta:** Padronizar 2,40, "eletromagnético" e unidades em tipo reto. Retirar ou delimitar a promessa sobre movimento em duas dimensões. Fazer a revisão com busca dirigida, sem trocar o vocabulário por variação decorativa.

Localização: [src/partes/fundamentos.tex:153](../../src/partes/fundamentos.tex), PDF p. 15; [src/partes/gabarito_miolo_atividades.tex:479](../../src/partes/gabarito_miolo_atividades.tex), PDF p. 159; [src/partes/fundamentos.tex:712–721](../../src/partes/fundamentos.tex), PDF p. 29.

## Conferência dos itens oficiais

As respostas adaptadas coincidem com os gabaritos oficiais consultados. Isso confirma a alternativa, não a equivalência integral entre a adaptação e a demanda da prova original.

| Item | Origem | Resposta oficial e na apostila | Fontes |
|---|---|---|---|
| Região deformável | 2024, 2º dia, caderno 5, questão 119 | B | [Prova](https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D2_CD5.pdf), [gabarito](https://download.inep.gov.br/enem/provas_e_gabaritos/2024_GB_impresso_D2_CD5.pdf) |
| Sirene e radar | 2024, 2º dia, caderno 8, questão 109 | D | [Prova](https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D2_CD8_ampliada.pdf), [gabarito](https://download.inep.gov.br/enem/provas_e_gabaritos/2024_GB_impresso_D2_CD8.pdf) |
| Itaipu | 2016, 1º dia, caderno 1 azul, questão 47 | C | [Prova](https://download.inep.gov.br/educacao_basica/enem/provas/2016/CAD_ENEM_2016_DIA_1_01_AZUL.pdf), [gabarito](https://download.inep.gov.br/educacao_basica/enem/gabaritos/2016/GAB_ENEM_2016_DIA_1_01_AZUL.pdf) |
| Iglu e geladeira | 2024, 2º dia, caderno 7, questão 122 | A | [Prova](https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D2_CD7.pdf), [gabarito](https://download.inep.gov.br/enem/provas_e_gabaritos/2024_GB_impresso_D2_CD7.pdf) |

O item da cafeteira, questão 129 do caderno 7 de 2024, está anulado no gabarito oficial. A apostila já o substituiu por uma questão própria de aquecedor. Essa correção foi preservada e não aparece como pendência.

## Leitura por parte

| Parte | Diagnóstico | Próxima intervenção |
|---|---|---|
| Fundamentos | Tem exemplos de conversão e distingue distância de deslocamento. As definições de ordem de grandeza e proporção inversa precisam de ajuste; faltam apoio geométrico e treino visual. | A02, A03, A08, A10, A11, A12 e A22. |
| Mecânica | A sequência vai de movimento a forças, colisões, rotação e fluidos. Há um erro no gabarito e condições importantes ficam implícitas. | A01, A09, A11, A12, A13 e A14; desenhar forças em A21. |
| Energia | Os exemplos resolvidos cobrem trabalho, potência, conservação e rendimento. É preciso delimitar sistemas e distinguir perdas reais do limite térmico. | A07 e A15; esclarecer o gráfico de trabalho em A12 e a figura em A29. |
| Gravitação | Peso, atração, Kepler e marés recebem abordagem introdutória. As leis e os modelos dependem quase só de descrição verbal. | Desenhar órbitas em A21 e declarar a cobertura de Universo em A23. Não encontrei erro numérico específico nesta parte. |
| Eletricidade e magnetismo | Há explicações de carga, tensão, corrente, consumo e medidores. Indução está incompleta, e circuitos não são desenhados. | A05, A10, A21 e A23; priorizar circuito fechado e série/paralelo. |
| Ondas, óptica e radiação | Radiação concentra os recursos visuais. O resumo de refração e o exemplo de painel solar precisam de distinções. | A16 e A17; acrescentar raios e imagens em A21. |
| Termologia | Calor e temperatura são diferenciados; há diagramas de transferência e transformação. Carnot e calor latente precisam de precisão. | A06 e A18; completar a condição do exercício integrador em A04. |
| Fechamento e gabarito | Há revisão, fórmulas, questões oficiais e rastreabilidade. Seis perguntas ficam sem orientação, e a renumeração dificulta a busca. | A19, A20, A23, A24, A26, A27 e A28. |
| Pré-textuais e PDF | Identificação editorial e metadados estão presentes. A citação literária tem origem incompleta, e o PDF não é marcado. | A25, A26 e A27. |

## Verificação técnica e visual

- A recompilação forçada e `latexmk -pdf src/main.tex` terminaram com código 0. O arquivo final é `build/main.pdf`, com 170 páginas A4. Não há erro fatal nem referência indefinida no log final da recompilação.
- Restam 16 avisos `Overfull \hbox`, de aproximadamente 2,04 pt, no sumário. A inspeção não mostrou texto cortado. Há avisos de `babel`, `memoir` e `fancyhdr`; não foram tratados como erros de conteúdo.
- A primeira tentativa encontrou um erro na especificação da ponta de seta TikZ em `src/figuras/estilo.tex`. O arquivo foi corrigido por alteração externa antes da compilação bem-sucedida. Esse bloqueio não existe no estado final e não foi corrigido por esta auditoria.
- As páginas renderizadas não mostraram sobreposição ou corte evidente. A conferência das caixas de palavras também não encontrou texto fora da página. Isso não substitui prova impressa nem inspeção ampliada de cada detalhe.
- O sumário exibe partes, capítulos e seções. Há marcadores e anotações de link no PDF. Não foi feito teste de clique em todos os destinos.
- O PDF tem metadados e texto extraível, mas `Tagged: no`. A acessibilidade por leitor de tela não foi validada.
- Artefatos de compilação, extração e renderização ficaram em `build/`, ignorado pelo Git. Nenhum PDF ou auxiliar foi adicionado ao versionamento.

Evidências locais: `build/auditoria_compilacao.log`, `build/auditoria_compilacao_final.log`, `build/auditoria_2026_10_10/main_layout.txt`, `build/auditoria_2026_10_10/main_bbox.html`, folhas `contato_01.png` a `contato_09.png` e páginas ampliadas. Os hashes e o inventário durável ficam em [evidencias.json](evidencias.json). Os achados também estão em [achados.json](achados.json) e no [painel de consulta](index.html).

## Ordem proposta de revisão

1. Corrigir A01 a A07 e conferir os trechos correspondentes no corpo, nos resumos e nos gabaritos.
2. Corrigir definições e condições de uso em A08 a A18. Completar A19 e resolver a correspondência de capítulos em A20.
3. Acrescentar poucos recursos de alto uso: forças, circuitos, vetores e leitura de gráficos. Reclassificar a tabela de cobertura e distinguir prática guiada de prática independente.
4. Revisar fontes, escopo da licença, acessibilidade e legibilidade das tabelas. Tratar os ajustes de figura e notação na mesma rodada editorial.

Não é necessário reescrever toda a apostila para iniciar essa revisão. Os erros P1 têm localização definida. As ampliações didáticas exigem decisões de carga horária, por isso foram separadas das correções conceituais.

## Registro dos capítulos lidos

| Nº | Capítulo | Página inicial do PDF |
|---:|---|---:|
| 1 | Grandezas físicas, unidades e notação científica | 13 |
| 2 | Ordem de grandeza, medidas e interpretação de fenômenos | 21 |
| 3 | Gráficos, vetores e operações básicas | 26 |
| 4 | Cinemática | 33 |
| 5 | Leis de Newton e diagramas de forças | 45 |
| 6 | Forças no cotidiano: peso, normal, atrito e tração | 48 |
| 7 | Quantidade de movimento, impulso e conservação | 51 |
| 8 | Movimento circular e força centrípeta | 55 |
| 9 | Equilíbrio, torque e centro de massa | 58 |
| 10 | Hidrostática: pressão, empuxo e flutuação | 61 |
| 11 | Trabalho e potência | 67 |
| 12 | Energia cinética e energia potencial | 71 |
| 13 | Conservação da energia mecânica | 74 |
| 14 | Rendimento e uso responsável da energia | 77 |
| 15 | Força peso e aceleração da gravidade | 82 |
| 16 | Gravitação universal e leis de Kepler | 85 |
| 17 | Movimentos celestes, marés e modelos de Universo | 88 |
| 18 | Carga elétrica, força elétrica e campo elétrico | 91 |
| 19 | Potencial elétrico, capacitores e blindagem | 93 |
| 20 | Corrente elétrica, resistência e lei de Ohm | 95 |
| 21 | Circuitos elétricos, potência e consumo de energia | 97 |
| 22 | Corrente contínua, corrente alternada e medidores elétricos | 99 |
| 23 | Campo magnético, ímãs e magnetismo terrestre | 101 |
| 24 | Ondulatória | 104 |
| 25 | Luz, espelhos e formação de imagens | 112 |
| 26 | Lentes e instrumentos ópticos | 114 |
| 27 | Radiação e ondas eletromagnéticas | 117 |
| 28 | Temperatura, calor e escalas termométricas | 127 |
| 29 | Transferência de calor e equilíbrio térmico | 129 |
| 30 | Dilatação térmica, calor específico e calor latente | 131 |
| 31 | Gases ideais e transformações gasosas | 134 |
| 32 | Leis da Termodinâmica, máquinas térmicas e ciclo de Carnot | 137 |
| 33 | Fenômenos térmicos do cotidiano, clima e ciclo da água | 139 |
| 34 | Revisão geral por competências | 143 |
| 35 | Lista de fórmulas comentada | 145 |
| 36 | Questões integradoras no estilo ENEM | 147 |
| 37 | Gabarito comentado | 150 |
| 38 | Fontes e rastreabilidade | 166 |

## Limites da auditoria

A leitura e a conferência não demonstram eficácia em sala. Não houve aplicação com estudantes, avaliação de tempo de resolução, teste de impressão nem uso de leitor de tela. A referência bibliográfica completa dos itens Unesp/PUC-Rio e a fonte literal do prefácio continuam pendentes. A revisão foi feita sobre fontes locais com alterações não publicadas; os hashes permitem identificar esse estado, mas os achados devem ser revalidados depois de novas edições.

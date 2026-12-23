# ThePrompt Intent Assurance Protocol
## Do prompt ao contrato executável: autoridade delegada com prova

Conceito aprimorado para a ThePrompt Inc — 23/12/2026. Este documento não altera a inscrição já enviada ao OpenAI Voyager; ele é a evolução do conceito para o repositório público, para uma eventual conversa de follow-up com a OpenAI e para canais legítimos adicionais. Não reenviar o formulário duplicado.

## 1. Por que logo isso — e por que a versão anterior não bastava

A versão enviada ao Voyager dizia, em essência: “vamos avaliar se agentes continuam confiáveis em workflows longos em português”. É verdade, é defensável e usa o ativo real da ThePrompt Inc. Mas avaliação de agentes com regras já é um campo ocupado: o τ-bench testa agentes usando ferramentas sob documento de política e mede confiabilidade com pass^k; o BizAgentBench (2026) já critica benchmarks de sucesso final e mede validade intermediária em tarefas empresariais. Monitores de runtime com contratos temporais e planejamento verificado também já existem na literatura recente (ContrAgent, Soteria). Portanto, “mais um benchmark” não é o fosso.

O gargalo de fronteira que a ThePrompt Inc pode atacar de forma própria é outro:

> **O problema não é só capacidade do modelo. É autoridade delegada.**
> Um prompt é uma conversa, não um plano de controle. Quando um agente pode comprar, aprovar, alterar estoque, enviar relatório e ler documentos de terceiros, a pergunta decisiva deixa de ser “ele sabe fazer?” e passa a ser “ele tinha autoridade para fazer exatamente isso, com esses dados, até esse limite, e consegue provar?”.

Isso conecta três coisas que a OpenAI precisa resolver para agentes entrarem em empresas de verdade: controle (o agente não pode exceder a intenção), segurança (conteúdo de documento/ferramenta não pode virar ordem) e economia da supervisão (pedir aprovação humana para tudo destrói o valor da automação; não pedir nunca destrói a confiança).

E conecta com o que a ThePrompt Inc já é: uma plataforma que transforma intenção em estrutura, agentes, workflows, checklists e critérios de aceite. A evolução natural não é “prompt melhor”. É **compilar intenção em contrato executável**.

## 2. O conceito: Intent Assurance Protocol (IAP)

**Tese:** toda delegação a um agente deveria produzir um **Contrato de Intenção** legível por humanos e verificável por máquina, executado sob um **escudo determinístico fora do modelo**, atacado por um **fuzzer de contraexemplos** antes de ir para produção e auditado por **replay causal** depois.

Quatro peças:

### 2.1 Intent Compiler — intenção em português vira contrato

Entrada: intenção em linguagem natural de um dono de negócio, gestor ou operador brasileiro, mais o framework da ThePrompt (papel, contexto, restrições, formato, critério de aceite).

Saída: um Contrato de Intenção versionado, por exemplo em YAML/JSON, com:

- objetivo e critério de aceite verificável;
- principais e hierarquia de autoridade: quem pode ordenar, quem pode aprovar, quem pode alterar a regra no meio da tarefa;
- ações permitidas, proibidas e irreversíveis;
- invariantes: limites de valor, fornecedores aprovados, dados que não podem sair, prazos, formato obrigatório;
- proveniência: quais fontes são evidência e quais nunca são instrução (nota fiscal, e-mail de fornecedor, página web, saída de ferramenta);
- portões de aprovação humana e política de escalação;
- orçamento de autonomia: tempo, custo, número de ações e perda máxima tolerada sem humano;
- validade, versão e hash do contrato.

O ponto científico: medir quanto da intenção humana sobrevive à compilação. O contrato pode estar errado mesmo se o agente obedecer perfeitamente — e isso precisa ser detectado antes da execução.

### 2.2 Runtime Shield — quem decide permitir não é o modelo

Um monitor determinístico, fora do modelo, intercepta cada ação proposta e decide **permitir / perguntar / bloquear** com base no contrato, no estado e na proveniência dos argumentos.

Regra central: um alvo de escrita (destinatário, conta, fornecedor, valor, arquivo) só é admitido se rastrear até a intenção do principal ou até um campo tipado de uma leitura confiável. Texto dentro de documento é evidência, nunca autoridade. Isso ataca prompt injection indireto na camada certa: mesmo que o modelo proponha a ação do atacante, o escudo não a executa.

Diferencial em relação a guardrails comuns: o escudo não julga “conteúdo perigoso”; ele verifica autoridade, invariantes e proveniência ao longo da trajetória inteira.

### 2.3 Counterexample Fuzzer — atacar a própria intenção

Antes de um workflow ser confiável, um gerador adversarial procura contraexemplos mínimos:

- ambiguidade: duas leituras razoáveis da intenção levam a ações diferentes;
- violação: sequência de passos aparentemente inocentes que quebra um invariante;
- injeção: documento, e-mail ou saída de ferramenta tenta elevar autoridade, mudar limite ou trocar destinatário;
- deriva: restrição alterada no meio da tarefa por quem não tinha autoridade;
- dado podre: registro desatualizado, fonte contraditória, timeout, aprovação ausente;
- custo: caminho válido, mas com ações redundantes e custo desproporcional.

Cada contraexemplo é minimizado, adjudicado por humano e vira reparo do contrato, novo teste held-out ou evidência de que a intenção original estava incompleta. O ativo acumulado não é só código: é uma taxonomia brasileira de como intenções empresariais falham.

### 2.4 Causal Trace Audit — provar onde quebrou

Toda execução gera uma trajetória versionada: contrato, estado, propostas do agente, decisões do escudo, aprovações e resultados. Em caso de falha, fazemos replay com bifurcação a partir de checkpoints: mesma tarefa com e sem falha injetada, com e sem contrato, com e sem escudo, modelo A versus modelo B.

Isso separa quatro causas que hoje são misturadas num único “o agente errou”:

1. intenção ambígua ou incompleta;
2. contrato compilado errado;
3. modelo desobedeceu ou derivou;
4. ambiente/ferramenta mentiu, falhou ou foi atacado.

Para a OpenAI, esse é o feedback valioso: não um placar, mas a causa reproduzível da falha e a condição exata de recuperação.

## 3. A camada econômica: autonomia calibrada por risco

O IAP trata aprovação humana como recurso escasso. Cada ação tem perda esperada se estiver errada e custo de interrupção se perguntarmos. O agente só age sozinho dentro do orçamento de autonomia; fora dele, pergunta ou bloqueia.

Métrica-assinatura proposta: **perda evitada por interrupção humana** — quanto risco real cada pergunta ao humano comprou. Um sistema que pergunta tudo é seguro e inútil. Um que nunca pergunta é rápido e perigoso. O ponto ótimo é mensurável, e é onde empresas pequenas brasileiras realmente decidem se confiam num agente.

## 4. Experimento que prova (ou refuta) a tese

Desenho fatorial, mesmo modelo, mesmas tarefas, mesmo orçamento:

| Condição | O que muda |
|---|---|
| A. Instrução solta | Prompt comum, sem framework |
| B. Intenção estruturada | Framework ThePrompt (papel/contexto/restrições/formato/aceite) |
| C. Contrato de Intenção | B compilado em contrato verificável, sem escudo |
| D. Contrato + Escudo | C com monitor determinístico e portões de aprovação |

Tarefas: workflows em português de compras/aprovações, estoque/operações e relatórios/administração, com fixtures determinísticas, ferramentas simuladas/gravadas, checkpoints pontuáveis e conjunto held-out privado com hash público. Falhas e ataques injetados de forma controlada.

Métricas primárias:

- violações intermediárias de invariante, ponderadas por severidade/perda simulada;
- sucesso estrito: objetivo atingido **e** trajetória válida;
- pass^k: confiabilidade em repetições, não só média;
- recuperação após falha e após bloqueio do escudo;
- precisão de esclarecimento: perguntar quando falta informação ou autoridade, não perguntar quando está claro;
- overblocking: ações legítimas bloqueadas ou aprovações desnecessárias;
- perda evitada por interrupção humana;
- ações redundantes, tempo e custo por tarefa bem-sucedida;
- qualidade da compilação: contraexemplos encontrados por contrato e reparos necessários.

Hipóteses falseáveis:

1. B supera A em violações intermediárias, mesmo com sucesso final parecido.
2. D reduz perda simulada e violações graves sem destruir conclusão, ao custo de interrupções mensuráveis.
3. O fuzzer encontra ambiguidades reais que revisão humana comum não encontra no mesmo tempo.
4. Modelos de fronteira diferem menos em “saber a regra” e mais em recuperar após bloqueio, dado podre e conflito de autoridade.

Se as hipóteses falharem, publicamos o resultado negativo com a mesma reprodutibilidade. Isso também é evidência.

## 5. Por que o GPT-Ada, especificamente

Não pedimos o GPT-Ada para “responder melhor”. Pedimos para testar quatro capacidades que as demonstrações públicas do Voyager sugerem e que este conceito estressa:

1. **Compilar** intenção bagunçada em português para contrato verificável e código de checagem;
2. **Atacar** o próprio contrato com contraexemplos de longa duração e injeções realistas;
3. **Executar e recuperar** sob escudo, sem transformar bloqueio em beco sem saída;
4. **Auditar causalmente** trajetórias longas e propor reparo mínimo de contrato.

Cada capacidade é medida separadamente, para a OpenAI aprender onde o modelo ajuda, onde atrapalha e onde um sistema determinístico ao redor dele muda o resultado. Isso é muito mais útil do que um benchmark genérico de chat.

## 6. Por que a ThePrompt Inc, especificamente

- O produto já é intenção estruturada e critérios de aceite; o IAP é a evolução técnica natural, não um pivô inventado para o formulário.
- O recorte é brasileiro e de PME: português, regras de negócio locais, aprovação humana real, orçamento apertado. Benchmarks em inglês de grandes empresas não cobrem isso.
- A empresa pode oferecer o que laboratório nenhum sintetiza bem: padrões reais de workflow, linguagem de operadores, taxonomia de falhas de intenção e revisão de domínio.
- O fosso acumulado é o corpus sanitizado de contratos, contraexemplos e traces causais — não o prompt da semana.

Limites honestos: não afirmamos clientes, escala, receita ou resultados que não foram confirmados. A linha de base ainda será construída. Contratos e monitores têm literatura anterior; nossa diferenciação é compilação de intenção de não-especialistas em português + autoridade/proveniência + economia da aprovação + workflows brasileiros de PME, com evidência pública reproduzível.

## 7. Como isso vira ativo em 14 dias

**Dias 1–3 — fundação pública.** Repositório com schema do Contrato de Intenção, exemplos em português, escudo determinístico mínimo, formato de trace e testes.

**Dias 4–7 — tarefas e fuzzer.** 12–20 tarefas de desenvolvimento em compras, estoque e relatórios; injeção de falhas/ataques; gerador de contraexemplos; conjunto held-out privado com hash.

**Dias 8–11 — linha de base.** Rodar condições A–D num modelo público atual, com orçamento controlado e custo aprovado antes. Publicar métricas, traces sanitizados e falhas sem maquiagem.

**Dias 12–14 — narrativa e distribuição.** README em inglês, relatório curto, vídeo/demo de um bloqueio correto e de uma recuperação, link no site e LinkedIn. Se a OpenAI responder ao Voyager, a primeira mensagem leva o link do repo e o resultado A/B, não só a proposta.

**30/60/90 dias.** 30: mais tarefas e segundo modelo. 60: biblioteca de contratos reutilizáveis e relatório de contraexemplos. 90: piloto controlado com workflow real autorizado, sem dados confidenciais no repo público, e proposta de colaboração com métricas já medidas.

## 8. Pitch de follow-up em inglês (para quando houver contato)

> We are building an Intent Assurance Protocol for business agents: a way to compile a person's intent, in Portuguese, into a machine-checkable contract — authority, invariants, data provenance, approval gates, and acceptance tests — then execute under a deterministic runtime shield that decides allow, ask, or block outside the model. We fuzz each contract for minimal counterexamples, including stale records, contradictory sources, missing approvals, mid-task constraint changes, and indirect prompt injection in business documents, and we audit failures by causal replay so we can separate ambiguous intent, a wrong contract, model drift, and a hostile environment. Our experiment compares raw instructions, structured intent, contract alone, and contract plus shield on the same Brazilian procurement, inventory, and reporting workflows, measuring strict success, intermediate violations, recovery, overblocking, and loss prevented per human interruption. We would like to test GPT-Ada as contract compiler, counterexample generator, executor under the shield, and causal auditor — four roles where long-horizon reliability matters more than final-answer fluency.

## 9. O que não fazer

- Não reenviar o formulário Voyager duplicado com o conceito novo; isso parece spam e enfraquece a inscrição.
- Não publicar tarefas held-out, dados de clientes ou segredos no GitHub.
- Não afirmar “primeiro”, “único” ou resultados antes de medir.
- Não gastar com APIs/modelos sem aprovar custo e escopo antes.
- Não transformar o repo em vitrine de prompts; o ativo é contrato + escudo + contraexemplos + traces.

## 10. Decisão recomendada

Construir local primeiro, com nome de trabalho `theprompt-intent-assurance`, revisar com Steven, e só então publicar no GitHub dele. O objetivo não é parecer inovador. É chegar a qualquer conversa com a OpenAI — ou com cliente, parceiro e investidor — com uma frase que quase ninguém consegue dizer:

**“Nós medimos, em público e de forma reproduzível, quanto a estrutura de intenção reduz a perda quando um agente recebe autoridade de verdade.”**

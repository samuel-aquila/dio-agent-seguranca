# DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## Três palavras para começar

- **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## Comece em 3 passos

### 1 Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2 Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3 Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa uma vulnerabilidade de laboratório como um profissional e orienta a correção | "Esse login está seguro contra SQL Injection?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

** Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

** Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

** Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

** Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe (inclui security-basics.md)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── exemplos/                Código de laboratório para testar a skill de segurança
├── images/                  Capturas da análise feita pelo agente
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## Especialização de segurança (Desafio de Projeto)

Este repositório é o DIO Agent **evoluído com uma especialização em análise de vulnerabilidades**. O agente deixa de responder direto sobre segurança e passa a conduzir uma análise como um profissional de AppSec faria: entende o contexto, avalia o risco e orienta a correção — tudo com arquivos Markdown, sem treinar nenhum modelo.

### Por que essa especialização

Segurança é uma área em que a resposta pronta ensina pouco e pode ser perigosa. Um mentor que **pergunta o contexto antes de agir**, classifica a falha com vocabulário profissional (OWASP, CWE, MITRE ATT&CK) e sempre fecha com a correção forma um estudante que reconhece o padrão no próximo caso. O foco é defensivo do início ao fim.

### Arquivos criados e alterados

| Arquivo | O que é |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | **Criado.** O roteiro que o agente segue: pedir contexto, identificar e classificar a falha, avaliar risco, orientar a correção e validar. |
| `skills/vulnerability-analysis/README.md` | **Criado.** Explica a skill para pessoas. |
| `agent/knowledge/security-basics.md` | **Criado.** Fundamentos: vulnerabilidade/ameaça/risco, tríade CIA e boas práticas. |
| `exemplos/app_vulneravel.py` e `app_corrigido.py` | **Criados.** Login com SQL Injection e a versão parametrizada, para testar a skill. |
| `agent/persona.md` | **Alterado.** Trecho descrevendo como o agente age quando atua em segurança. |
| `AGENTS.md` | **Alterado.** Nova linha na tabela de skills e registro do arquivo de conhecimento. |
| `README.md` | **Alterado.** Esta seção e a linha na tabela de skills. |

### Como rodar o agente

1. Instale o harness (**Hermes**) seguindo a documentação indicada neste README.
2. Baixe este repositório (`git clone` ou Download ZIP).
3. Abra o terminal **dentro da pasta do projeto** e rode `hermes` ali — aberto em outro lugar, o agente não encontra os arquivos.
4. Converse naturalmente. Ao trazer uma preocupação de segurança (ex.: "esse login é seguro?"), o agente aplica a skill de análise de vulnerabilidades.

Para testar: peça ao agente para analisar `exemplos/app_vulneravel.py`, aplique a correção de `app_corrigido.py` e peça uma nova análise para confirmar que a falha foi mitigada.

### Melhoria escolhida

Entre as ideias sugeridas no desafio, adotei o **formato padrão de análise**: toda avaliação sai no mesmo molde (vulnerabilidade, local, classificação, tríade afetada, impacto, probabilidade, severidade e correção). Assim o estudante compara casos diferentes com o mesmo critério, e a análise fica consistente de um uso para o outro.

### Evidências

Capturas de uma conversa real com o agente especializado, rodando o harness na pasta do projeto (mais detalhes em [`images/`](images)):

**1. Análise do código vulnerável** — o agente carrega a skill e encontra o SQL Injection no `exemplos/app_vulneravel.py`:

![Análise do código vulnerável](images/01-analise-codigo-vulneravel.png)

**2. Classificação e formato padrão** — OWASP A03, CWE-89, MITRE ATT&CK T1190 e a análise no molde fixo de impacto, probabilidade e severidade:

![Classificação e formato padrão](images/02-classificacao-e-formato-padrao.png)

**3. O agente pergunta o contexto antes de agir** — diante de um servidor Ubuntu de laboratório, ele levanta o cenário antes de sugerir qualquer comando:

![Agente pergunta o contexto](images/03-agente-pergunta-contexto.png)

**4. Validação da correção** — nova análise confirmando que o SQL Injection foi mitigado no `exemplos/app_corrigido.py`:

![Validação da correção](images/04-validacao-da-correcao.png)

---

## Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente.

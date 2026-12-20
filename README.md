# 🛡️ GuardiAI — agente inteligente para cibersegurança

> Um mentor de IA para aprender na [DIO](https://dio.me), agora com o olhar de quem trabalha com segurança.

O **GuardiAI** é um agente inteligente para **cibersegurança e análise de vulnerabilidades**. Ele é um fork do [**DIO Agent**](https://github.com/digitalinnovationone/dio-agent): mantive o mentor que acompanha seus estudos e sua carreira, e dei a ele uma especialização em **AppSec** — a área que cuida para que a aplicação não abra brecha por onde ninguém devia entrar.

Na prática, continua sendo o mesmo companheiro de estudos. Só que, quando você traz um código, uma configuração ou um servidor de laboratório, ele para antes de agir: pergunta o contexto, avalia o que pode dar errado e te conduz pela análise como um profissional faria. Sem resposta pronta e sem mexer em sistema de ninguém — o objetivo é você aprender a pensar como analista. 🕵️

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🛡️ A especialização GuardiAI

**O que mudou e por quê.** Nenhum modelo foi treinado: o agente aprende com o que está escrito nos arquivos. Acrescentamos uma persona de especialista em segurança, dois roteiros (skills) e um arquivo de conhecimento, para que ele conduza uma análise como um profissional — **perguntando o contexto antes de agir**, avaliando impacto, probabilidade e severidade e orientando a correção sem entregar resposta pronta. Isso transforma o mentor em alguém que ensina você a raciocinar em segurança, e não em alguém que só entrega um relatório.

| Arquivo | O que faz |
|---------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro do GuardiAI: contexto → classificação → exploração conceitual → MITRE ATT&CK → impacto/probabilidade/severidade → correção. Tem um [`README.md`](skills/vulnerability-analysis/README.md) que explica para pessoas. |
| [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) | **Melhoria escolhida:** valida a correção com checklist e testes de laboratório, fechando o ciclo encontrar → corrigir → testar. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Vocabulário: vulnerabilidade × ameaça × risco, tríade CIA, boas práticas e MITRE ATT&CK. |
| [`agent/persona.md`](agent/persona.md) | Trecho "Modo GuardiAI": pergunta antes de agir, não entrega payload, respeita o escopo. |
| [`AGENTS.md`](AGENTS.md) | Registra as duas skills e o conhecimento novo, para o agente saber quando usá-los. |

**Melhoria escolhida:** a skill de **testes de segurança**. Depois de corrigir uma falha, o GuardiAI valida a mitigação com um checklist curto e registra o antes/depois — exatamente a evidência que o desafio pede no portfólio.

> ⚠️ Toda análise e todo teste usam apenas código e servidores **seus, de laboratório**. O GuardiAI nunca sugere mexer em sistema de terceiros.

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

**Usando OpenCode (o harness deste fork):** instale pela [documentação oficial](https://opencode.ai/docs) e rode `opencode` **dentro da pasta do projeto**. O terminal precisa estar aberto na pasta que tem o `AGENTS.md` — aberto em outro lugar, o agente não encontra os seus arquivos.

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Conduz uma análise AppSec como profissional: contexto, MITRE ATT&CK, impacto/probabilidade/severidade e correção | "Como especialista em AppSec, analise o `agent/app.py`." |
| [Testes de segurança](skills/security-testing/SKILL.md) | Valida uma correção com checklist e testes de laboratório | "Testa de novo pra ver se o SQL Injection foi mitigado." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades (GuardiAI)**

```
Como especialista em AppSec, analise o agent/app.py.
- O que é o sistema e onde ele roda: [ex: exemplo de laboratório, código meu]
- O que você já tentou: [ex: rodei, mas não sei se está seguro]
Encontre a falha, explique a exploração, cite o MITRE ATT&CK
e me oriente a corrigir. Não quero a resposta pronta.
```

**✅ Testes de segurança**

```
Agora valide a correção com a skill de testes de segurança.
O que devo testar para confirmar que o SQL Injection foi mitigado?
Me pergunta o contexto antes de sugerir qualquer comando.
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-guard-ai/
├── README.md                        Este guia
├── AGENTS.md                        Definição do agente (lida pelo harness)
├── CLAUDE.md                        Atalho para o Claude Code
├── Entendendo o Desafio.md          Enunciado do desafio da DIO
├── agent/
│   ├── persona.md                   Personalidade + modo GuardiAI
│   ├── app.py                       Exemplo vulnerável para análise
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md       NOVO: conceitos de segurança
├── skills/
│   ├── vulnerability-analysis/      NOVO: SKILL.md + README.md
│   ├── security-testing/            NOVO: SKILL.md + README.md (melhoria)
│   └── ...                          Skills originais do DIO Agent
└── docs/
    ├── glossary.md                  Glossário de termos
    └── youcom-mcp.md                Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀

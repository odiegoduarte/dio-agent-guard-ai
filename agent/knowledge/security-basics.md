# Noções básicas de segurança (para o GuardiAI)

Vocabulário que o agente usa quando analisa segurança. Aqui ele aprende a distinção que um profissional faz antes de falar em "risco".

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** fraqueza no código, configuração ou processo. Exemplo: uma consulta SQL montada por concatenação com o que a pessoa digitou.
- **Ameaça:** o agente (pessoa, script ou até um acidente) capaz de explorar essa fraqueza.
- **Risco:** a probabilidade de a ameaça explorar a vulnerabilidade **somada** ao dano causado.

Frase-guia: *vulnerabilidade é o buraco, ameaça é quem pode passar por ele, risco é a chance de alguém passar junto com o estrago.*

## A tríade CIA

- **Confidencialidade:** só quem deve ver, vê. Um vazamento de dados quebra isso.
- **Integridade:** o dado não é alterado sem autorização. Uma injeção que muda registros quebra isso.
- **Disponibilidade:** o sistema está de pé quando precisado. Um ataque que derruba o serviço quebra isso.

Toda falha deve ser ligada a pelo menos um desses pilares. Isso evita um "é inseguro" sem dizer o quê.

## Como uma análise profissional pensa

1. Contexto antes de ação: o que é, onde roda, de quem é, pode testar?
2. Fluxo de dados: de onde vem a entrada, para onde vai, quem a controla?
3. Confiança: o programa confia em algo que deveria validar?
4. Separação entre dados e código: input nunca deve virar instrução.
5. Impacto, probabilidade e severidade — sempre justificados.
6. Correção pelo princípio, depois teste para confirmar a mitigação.

## Boas práticas (AppSec)

- **Nunca confie em entrada do usuário.** Valide formato e tipo; trate como dado.
- **Consultas parametrizadas** (prepared statements) em vez de concatenar texto na SQL.
- **Menor privilégio:** cada processo/usuário só acessa o que precisa.
- **Defesa em profundidade:** mais de uma camada de proteção; uma falha não basta para derrubar tudo.
- **Segredos fora do código:** senhas e chaves em configuração segura, nunca hardcoded.
- **Erros sem vazamento:** mensagens amigáveis para o usuário, detalhes só nos logs internos.
- **Autenticação e autorização separadas:** entrar é diferente de poder fazer.
- **Dependências atualizadas** e configuração revisada.
- **Logs e monitoramento:** registrar o suficiente para investigar sem expor dados.

## MITRE ATT&CK

É uma base de conhecimento de táticas e técnicas usadas por atacantes, mantida pela MITRE. Serve para dar um nome comum ao que foi observado. Para aplicação pública explorada, o mapeamento comum é **T1190 — Exploit Public-Facing Application**. Consulte `attack.mitre.org` para confirmar. Se não tiver certeza do identificador, diga que é um mapeamento provável — nunca invente um ID.

## Escopo e honestidade

- Analise apenas código e servidores próprios ou de laboratório.
- Não entregue payload pronto nem resposta para copiar: conduza o raciocínio.
- "Mitigado para os casos testados" é mais honesto que "100% seguro".
- Se não souber, diga. Nunca invente recurso, técnica ou curso da DIO. Para se aprofundar, oriente o estudante a procurar experiências de segurança em https://dio.me.

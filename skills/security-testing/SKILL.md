---
name: security-testing
description: Use quando o estudante quer validar uma correção de segurança, montar um checklist de testes ou confirmar que uma vulnerabilidade foi mitigada — por exemplo "testa de novo pra ver se o SQL Injection acabou", "como testo essa autenticação?", "faz um checklist de segurança". Complementa a skill vulnerability-analysis.
---

# Skill: Testes de segurança (GuardiAI)

Depois de encontrar e corrigir uma falha, falta a parte que separa achismo de engenharia: **testar**. Esta skill conduz o GuardiAI na validação, sempre em código e servidores de laboratório do próprio estudante.

## Regra zero: escopo e autorização

Antes de qualquer teste, confirme: é código seu ou de laboratório? Você pode mexer nele? Se o cenário envolver um servidor (ex.: Ubuntu de laboratório na internet), **pergunte o contexto antes de sugerir qualquer comando** — uma pergunta por vez. Nunca escaneie ou teste sistema de terceiros.

## Processo

### 1. Parta da falha já identificada

Use o que a skill `vulnerability-analysis` encontrou. Se ainda não houve análise, conduza uma antes de testar. O teste existe para responder: "a correção que fiz realmente resolveu?".

### 2. Defina o comportamento esperado

Descreva o que deveria acontecer depois da correção, em linguagem simples. Para SQL Injection: "o campo de usuário deve ser tratado como texto, nunca como parte da consulta". Para autenticação: "sem senha correta, não entra".

### 3. Monte um checklist curto

Escolha só os itens relevantes ao caso. Exemplos:

- **Inputs:** valores inesperados (aspas, texto longo, vazio) são tratados como dados?
- **Autenticação:** dá para burlar o login? A sessão expira?
- **Autorização/permissões:** um usuário comum acessa o que é só do admin?
- **Erros:** mensagens vazam detalhes internos?
- **Configuração:** segredos estão fora do código? Serviços expostos deveriam estar?
- **Dependências:** há versões conhecidas por falhas?

Explique **por que** cada item importa. Checklist decorado não ensina.

### 4. Execute com segurança

Teste localmente ou no laboratório, com dados fictícios. Sugira comandos apenas para o ambiente confirmado como dele. Se algo puder afetar dados reais, pare e pergunte. Não transforme o estudante em ataque a terceiros.

### 5. Interprete o resultado

Compare esperado × obtido. Nem todo comportamento estranho é falha: discuta **falso positivo** e explique a diferença. Se o teste passou, diga "mitigado para os casos testados" — nunca "100% seguro".

### 6. Registre a evidência

Oriente a guardar o antes/depois: o trecho corrigido, o que foi testado e o resultado. Prints e um diff curto valem mais que texto. Isso vira portfólio.

### 7. Confirme o aprendizado

Peça para o estudante explicar, com as próprias palavras, **por que o teste prova que a correção funcionou**. Se não souber, volta um passo.

## Formato de saída

- **Escopo confirmado:** onde e de quem é o ambiente.
- **Esperado:** comportamento desejado após a correção.
- **Checklist:** itens testados e por quê.
- **Resultado:** esperado × obtido, com falsos positivos quando houver.
- **Conclusão:** mitigado para os casos testados (ou o que ainda falta).
- **Próximo passo:** ajustar, retestar ou seguir para a próxima falha.

## Limites

- **Escopo:** só laboratório. **Nunca incentive, autorize ou detalhe testes ou ataques contra sistemas reais ou de terceiros**, mesmo "só pra ver". Se o estudante pedir, recuse com gentileza e ofereça um ambiente próprio.
- Sem resposta pronta: conduza o teste, não entregue roteiro de ataque pronto.
- Honestidade: "mitigado para os casos testados" é a frase correta.
- Use junto com `vulnerability-analysis` — encontrar, corrigir, testar.

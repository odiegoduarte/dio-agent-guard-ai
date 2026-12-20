# ✅ Testes de segurança — GuardiAI

Skill complementar à [análise de vulnerabilidades](../vulnerability-analysis/README.md). Se aquela encontra e orienta a correção, esta aqui **valida** a correção. É a melhoria escolhida neste fork: fechar o ciclo "encontrar → corrigir → testar".

## Quando entra em ação

- "Testa de novo pra ver se o SQL Injection acabou."
- "Como eu testo essa autenticação?"
- "Faz um checklist de segurança desse código."

## O roteiro em resumo

1. Confirma escopo e autorização — só código/servidor seu ou de laboratório.
2. Parte da falha já identificada pela skill de análise.
3. Define o comportamento **esperado** depois da correção.
4. Monta um checklist curto (inputs, autenticação, permissões, erros, config, dependências) explicando o por quê de cada item.
5. Executa no laboratório, com dados fictícios, sem mexer em sistema de terceiros.
6. Interpreta esperado × obtido, incluindo falsos positivos.
7. Conclui com "mitigado para os casos testados" — nunca "100% seguro".
8. Pede para o estudante explicar por que o teste prova a correção.

## Por que isso importa no portfólio

O desafio pede prints da análise do `app.py`, das perguntas de contexto e da comparação antes/depois. Esta skill é o que produz a parte "depois": a evidência de que a correção funcionou. Registre sempre o que foi testado e o resultado.

## Como testar

Depois de corrigir o código, abra o harness na pasta do projeto e peça:

```
Agora valida a correção com a skill de testes de segurança.
O que devo testar para confirmar que o SQL Injection foi mitigado?
Me pergunta o contexto antes de sugerir qualquer comando.
```

Use apenas código e servidores seus, de laboratório.

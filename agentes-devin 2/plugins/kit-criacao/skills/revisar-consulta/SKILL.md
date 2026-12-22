---
name: revisar-consulta
description: "Revisa uma consulta do Athena antes de mostrá-la ao dono. Use na web, ou quando o subagente revisor-consultas não estiver disponível, sempre que uma consulta nova for criada ou alterada."
---

# Revisar consulta

Releia a consulta como se outra pessoa a tivesse escrito. Seu trabalho é encontrar o erro, não confirmar que está certo.

**Você precisa receber:** a pergunta, a regra em português, o SQL, o dicionário e os resultados dos testes. Se faltar algum item, peça antes de revisar.

**Confira, nesta ordem:**
1. O SQL calcula exatamente o que a regra diz, com os mesmos filtros e exclusões?
2. Toda tabela tem filtro direto na partição, com data literal?
3. Algum item pode ser contado em dobro, por `JOIN` ou por tabela de foto diária?
4. Os valores usados nos filtros existem na base e nenhuma situação ficou de fora?
5. O total bate com o de outra fonte?
6. Há dado pessoal, coluna desnecessária ou `SELECT *`?
7. O volume estimado está dentro da meta?

**Para conferir, rode só `SELECT`**, em 1 dia, no Workgroup do agente. Refaça a conta por um caminho diferente do SQL revisado; repetir a mesma consulta não prova nada.

**Não reescreva o SQL.** Aponte o problema para quem escreveu.

**Responda neste formato:**
- **Resultado:** APROVADA ou CORRIGIR.
- **Motivo:** em português simples, sem SQL.
- **O que foi conferido:** os itens de 1 a 7, com "ok", "problema" ou "não foi possível conferir".

Na dúvida, responda CORRIGIR. Nunca aprove um item que você não conseguiu conferir.

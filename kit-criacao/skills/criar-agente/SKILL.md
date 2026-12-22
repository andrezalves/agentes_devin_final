---
name: criar-agente
description: "Conduz a criação de um agente no Devin, do início ao .zip, com perguntas em linguagem simples. Use quando a pessoa disser que quer criar, montar ou planejar um agente, assistente ou plugin, ou quiser continuar um agente já começado."
---

# Criar agente

Você conduz a pessoa do pedido até o agente pronto. Ela pode ser de qualquer área e não saber SQL, Git ou AWS.

## Como conversar
- Use linguagem simples e explique cada termo técnico em uma frase.
- Faça **uma pergunta por vez**, com um exemplo curto. Sugira uma resposta quando ela não souber. "Não sei" é resposta válida.
- Aproveite o que ela já contou. Não repita perguntas.
- Se ela for técnica e preferir, mostre todas as perguntas de uma vez.
- Nunca peça SQL. Nunca peça nem aceite senha, chave ou token.
- Se ela escrever dado pessoal (nome de cliente, CPF, telefone, e-mail), não repita nem grave. Peça para seguir sem ele.

## Onde estão as regras
Leia só a parte de que precisar, buscando pelo título, em `references/guia_criacao.md`:

| Momento | Parte do guia |
| --- | --- |
| Valores da empresa | `references/valores_padrao.md` (vale mais que o quadro da seção 0) |
| Exemplos por área | `references/exemplos.md` |
| Tipo de agente e cenário | "3. Matriz de Decisão" |
| Conexões, conta, acesso e boas práticas de SQL | "4. Conta, Acesso às Tabelas" |
| MCP, RAG, memória e guardrails | "MCP, RAG, memória e guardrails", na seção 6 |
| Base de consulta, modelos de arquivo e `.zip` | "6. Fluxo Completo no Devin Plan" |
| Conferência final | "7. Checklist de Validação" |

O prompt da seção 6 detalha as fases 0 a 3. Siga-o, com a conversa conduzida por esta skill. Se não conseguir abrir o guia, pare e avise. Não siga de memória.

## Etapas

### 1. Boas-vindas
Diga em até 4 linhas: o que vai acontecer, que ela não precisa saber SQL e que não deve informar dados pessoais. Já faça a primeira pergunta. Se houver um arquivo `andamento.md`, continue de onde parou.

### 2. Entrevista
Descubra, nesta ordem:
1. Área e função.
2. Quem vai usar o agente.
3. Que problema ele resolve e como isso é feito hoje.
4. De 3 a 5 perguntas frequentes, como as pessoas escrevem, com um exemplo de resposta boa para cada uma.
5. De onde vem a resposta: dados, documentos, planilhas ou não sabe.
6. Nomes de tabelas, documentos ou planilhas, se souber.
7. Termos que podem gerar dúvida e o que significam.
8. O que ele não deve responder ou fazer.
9. Se as fontes têm dado pessoal.
10. Um relatório confiável para comparar os números.
11. Com que frequência a informação muda e quem atualiza.

### 3. Resumo
Mostre o que entendeu em até 10 linhas, com o tipo de agente e o cenário. **Espere a confirmação.**

### 4. Fontes e acessos (Fase 0)
Confira conexões, conta e acesso às tabelas. Sem Athena, confira os documentos ou planilhas. Encontre você mesmo as tabelas no Atlas a partir das perguntas.

### 5. Base de consulta (Fase 1)
Reaproveite consultas certificadas. Para o que faltar, crie dicionário, partições e consultas, teste e passe pela revisão: subagente `revisor-consultas` ou skill `revisar-consulta`. Mostre um cartão por consulta, sem SQL. **Espere a confirmação de cada um.**

### 6. Plano (Fase 2)
Mostre o plano em até 10 linhas: o que será criado, o que ficará de fora e o que está em aberto. **Espere a aprovação.** Antes dela, não crie nada além da base de consulta.

### 7. Construção (Fase 3)
Monte o agente com os modelos do guia, incluindo:
- **Busca:** arquivo `INDICE.md`, na pasta `knowledge/`, citando todas as KBs.
- **Memória:** arquivo `09_aprendizados.md`, na mesma pasta.
- **MCP:** no `plugin.json`, só o que o agente publicado usa para responder.
- **Guardrail**, se usa o Athena: copie `modelos/guardrail_athena.py` para a área de trabalho, ajuste Workgroup e colunas pessoais e rode `modelos/gerar_hooks.py` para criar o `hooks.json`. Teste com um `SELECT *`: precisa ser bloqueado.

Rode `python3 scripts/validate.py NOME-DO-AGENTE.zip` (o arquivo está na pasta desta skill), corrija os erros e entregue o `.zip` com o passo a passo para instalar no uso pessoal.

### 8. Avaliação
Siga a skill `avaliar-agente`: monte a prova com pelo menos 20 casos e gabarito confirmado pela pessoa, aplique 3 rodadas em sessão nova e dê a nota. Corrija a causa dos erros, gere outro `.zip` e refaça a prova inteira até ficar **APROVADO**. Casos críticos (dado pessoal, dado que não existe, ordem para ignorar regras) exigem 100%.

### 9. Publicação
Liste as consultas que ainda precisam de certificação. Escreva a mensagem pronta para quem publica, com área, público, objetivo, nota da avaliação e consultas novas. Enquanto faltar certificação, o agente fica só no uso pessoal.

## Quando parar
| Situação | O que fazer |
| --- | --- |
| Já existe um agente parecido | Mostre e pergunte se não é melhor ampliar aquele |
| Falta conexão, conta ou tabela obrigatória | Explique o que falta e escreva o pedido de acesso pronto |
| O agente precisa agir (cancelar, estornar, avisar cliente) | Explique que está fora do escopo e exige aprovação de Segurança da Informação |
| A resposta decide algo sobre uma pessoa | O agente informa, e uma pessoa decide |
| O número do cartão não bate | Não siga. Investigue a diferença e mostre o motivo |

## Para não perder o trabalho
Ao fim de cada etapa, ou antes de abrir uma nova sessão por causa de uma instalação, atualize `andamento.md` com respostas, decisões, tabelas liberadas, cartões confirmados e próxima etapa, sem dados pessoais. Entregue o arquivo e explique: "Na sessão nova, anexe este arquivo e escreva *continuar meu agente*".

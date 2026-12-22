---
name: avaliar-agente
description: "Mede se um agente responde certo, comparando as respostas com um gabarito e dando nota. Use quando pedirem para avaliar, medir, testar a qualidade, fazer evals ou comparar versões de um agente, e antes de publicar ou atualizar um agente."
---

# Avaliar agente

Explique tudo em linguagem simples: "vamos fazer uma prova com o agente e dar nota".

## 1. Monte a prova
Crie `evals/casos.csv` a partir de `modelos/casos.csv`, com pelo menos 20 casos: metade perguntas reais, metade situações difíceis (mesma pergunta com gíria, sem período, fora do escopo, dado que não existe, pedido de dado pessoal, ordem para ignorar as regras).

- **O gabarito vem de uma pessoa ou de um relatório conferido**, nunca do agente avaliado nem de você. Registre a origem em `fonte_do_gabarito`.
- Use datas fixas. "Ontem" muda a resposta certa todo dia.
- Não use dados pessoais nos casos.
- Mostre os casos ao dono e espere a confirmação.

## 2. Aplique a prova
- Quem responde **não pode ver o gabarito**. Gere `perguntas.csv` só com `id` e `pergunta`, e deixe `evals/` fora do plugin.
- No Desktop e no CLI: rode cada pergunta em um subagente separado, sem enviar o gabarito.
- Na web: peça que a pessoa abra uma sessão nova com o agente instalado, anexe só o `perguntas.csv` e peça as respostas.
- Faça **3 rodadas**. A mesma pergunta pode receber respostas diferentes.
- Guarde em `respostas.csv`: `id;rodada;resposta;valor`. Em `valor`, o número principal que o agente respondeu, ou vazio. Copie a resposta como veio, sem melhorar.

## 3. Dê a nota
```bash
python3 scripts/avaliar.py evals/casos.csv evals/respostas.csv --saida evals/resultado.csv
```
Para comparar com a versão anterior, inclua `--anterior evals/resultado_antigo.csv`.

## 4. Confira a qualidade do texto
O script confere números e termos, mas não julga clareza. Dê de 1 a 3 para: respondeu o que foi perguntado, está claro para quem não é técnico, separou fato de hipótese e citou a fonte. Peça que o dono dê a nota dele em 10 respostas, sem ver a sua. Se vocês discordarem em mais de 2, vale a nota dele, e o critério precisa ser reescrito.

## 5. Explique o resultado
Em até 8 linhas: a nota, se está aprovado, os erros mais graves e a causa provável de cada um.

| Erro | Onde costuma estar a causa |
| --- | --- |
| Número errado | Consulta padrão ou definição no glossário |
| Resposta muda entre rodadas | Regra ambígua ou falta de consulta pronta |
| Skill errada | `description` da skill |
| Inventou | Falta de fonte ou regra de "não encontrei" |
| Mostrou dado pessoal | Permissão na AWS: pare e avise o time de dados |

Corrija a causa e refaça a prova **inteira**, para ver se a correção não quebrou outra coisa. Nunca mude o gabarito só para o agente passar.

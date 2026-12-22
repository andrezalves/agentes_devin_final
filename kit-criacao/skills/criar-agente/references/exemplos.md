# Exemplos por área

Use para mostrar o formato quando a pessoa travar. Os números são fictícios.

## Operação
- **Tipo:** Dados (Athena)
- **Quem usa:** Analistas e gerentes da operação
- **Problema:** Hoje abrimos vários painéis para entender por que os cancelamentos subiram.
- **Termos:** Cancelado = pedido cancelado antes da entrega.
- **Não faz:** Não cancela pedidos nem fala com clientes.
- **Confere com:** Painel diário de pedidos

| Pergunta | Uma resposta boa seria |
| --- | --- |
| Quantos cancelamentos tivemos ontem? | 610 de 10.000 pedidos (6,1%). A média das últimas quatro sextas foi 4,0%. |
| Quais sellers mais cancelaram na semana? | Lista com os 10 maiores, com quantidade e taxa. |
| Quais tickets estão fora do prazo? | Total fora do prazo e os motivos mais comuns. |

## Engenharia de processos
- **Tipo:** Combinado
- **Quem usa:** Donos de processo e operação
- **Problema:** Comparamos à mão o tempo real de cada etapa com o que o procedimento prevê.
- **Termos:** Tempo de etapa = da entrada até a saída da etapa.
- **Não faz:** Não altera procedimentos.
- **Confere com:** Relatório mensal de processos

| Pergunta | Uma resposta boa seria |
| --- | --- |
| Qual etapa da troca está mais lenta este mês? | Etapa de coleta: 3,2 dias, contra 2 dias previstos. |
| O que mudou na última versão do procedimento? | Lista das mudanças, com a versão e a data. |
| Qual é o tempo previsto para cada etapa? | Tabela com etapa, prazo e fonte. |

## Planejamento
- **Tipo:** Dados (Athena)
- **Quem usa:** Time de planejamento e gerentes
- **Problema:** Montamos o plano contra o realizado em planilha, uma vez por semana.
- **Termos:** Realizado = pedidos pagos e não cancelados.
- **Não faz:** Não altera o plano nem faz previsão.
- **Confere com:** Planilha oficial do plano

| Pergunta | Uma resposta boa seria |
| --- | --- |
| Quanto do plano do mês já foi realizado? | 68% do plano, com 65% dos dias úteis passados. |
| Quais categorias estão mais de 5% abaixo do plano? | Lista com categoria, plano, realizado e desvio. |
| Como estamos em relação ao mês passado? | Variação no mesmo número de dias úteis. |

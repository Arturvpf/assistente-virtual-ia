# Avaliação e Métricas

## Critérios de avaliação

O TutorIA Teórica foi avaliado com base nos seguintes critérios:

- identificação correta do tema da pergunta;
- resposta baseada exclusivamente na base de conhecimento;
- clareza e objetividade da explicação;
- recusa adequada quando a pergunta está fora do escopo;
- ausência de falsos positivos (não retornar seção errada para perguntas ambíguas).

## Perguntas de teste

| # | Pergunta | Resultado esperado | Resultado obtido |
|---|---|---|---|
| 1 | O que é uma Máquina de Turing? | Seção sobre Máquina de Turing | Retorna definição correta ✓ |
| 2 | O que é uma linguagem decidível? | Seção sobre linguagem decidível | Retorna explicação correta ✓ |
| 3 | O que diz o Teorema de Rice? | Seção sobre Teorema de Rice | Retorna explicação correta ✓ |
| 4 | RE é fechada por complemento? | Seção sobre fechamento de classes | Informa que RE não é fechada por complemento ✓ |
| 5 | O que é autômato com pilha? | Mensagem de fora do escopo | Responde com mensagem padrão ✓ |
| 6 | Qual a diferença entre decidível e reconhecível? | Seção sobre relação entre decidível e reconhecível | Identifica o tema correto pela frase composta ✓ |
| 7 | O que é redução por mapeamento? | Seção sobre redução por mapeamento | Retorna explicação correta ✓ |
| 8 | O que é co-reconhecível? | Seção sobre co-reconhecibilidade | Retorna explicação correta ✓ |
| 9 | O que é o Problema da Parada? | Seção sobre Teorema de Rice | Retorna seção que contém a explicação do Halting Problem ✓ |
| 10 | Como funciona uma rede neural? | Mensagem de fora do escopo | Responde com mensagem padrão ✓ |

## Casos de limite testados

| Entrada | Comportamento esperado | Resultado |
|---|---|---|
| Entrada vazia (só Enter) | Ignorar e aguardar nova pergunta | Correto ✓ |
| `ajuda` | Listar tópicos disponíveis | Correto ✓ |
| `historico` | Exibir perguntas da sessão | Correto ✓ |
| `sair` | Encerrar o programa | Correto ✓ |
| Ctrl+C | Encerrar sem erro | Correto ✓ |

## Conclusão

O assistente atende ao objetivo do protótipo: responder perguntas simples sobre os temas cadastrados e recusar perguntas fora da base de conhecimento. O sistema de pontuação por palavras-chave favorece frases compostas sobre palavras soltas, reduzindo falsos positivos em perguntas ambíguas. A abordagem é suficiente para uma demonstração inicial e pode ser evoluída com técnicas de similaridade textual, busca semântica ou modelos de linguagem em versões futuras.

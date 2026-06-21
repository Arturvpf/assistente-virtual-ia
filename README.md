# TutorIA Teórica

TutorIA Teórica é um assistente virtual simples para apoiar estudantes no estudo de Informática Teórica. O projeto foi desenvolvido como proposta para o Lab "Construa Seu Assistente Virtual Com Inteligência Artificial".

## Descrição

O assistente funciona pelo terminal e responde perguntas sobre temas básicos de computabilidade, usando uma base de conhecimento local em Markdown. Ele não usa APIs externas de IA. A ideia é demonstrar, de forma simples e organizada, como um agente pode consultar uma base de conhecimento e evitar respostas inventadas.

## Objetivo

Criar um protótipo funcional de assistente virtual acadêmico capaz de orientar estudantes em dúvidas introdutórias sobre:

- Máquinas de Turing;
- linguagens decidíveis;
- linguagens reconhecíveis;
- co-reconhecibilidade;
- reduções por mapeamento;
- Teorema de Rice;
- fechamento de classes.

## Funcionalidades

- Carrega uma base de conhecimento local em Markdown.
- Recebe perguntas pelo terminal.
- Identifica palavras-chave e frases compostas para determinar o tema.
- Retorna a seção correspondente da base com indicação do tema identificado.
- Informa quando não há informação suficiente para responder com segurança.
- Exibe o histórico de perguntas da sessão com o comando `historico`.
- Lista os tópicos disponíveis com o comando `ajuda`.
- Permite encerrar a conversa digitando `sair` ou com Ctrl+C.

## Estrutura de pastas

```text
assistente-virtual-ia/
|-- README.md
|-- data/
|   |-- base_conhecimento.md
|-- docs/
|   |-- documentacao_agente.md
|   |-- prompts.md
|   |-- avaliacao_metricas.md
|   |-- pitch.md
|-- src/
    |-- app.py
```

## Como executar

1. Acesse a pasta do projeto:

```bash
cd assistente-virtual-ia
```

2. Execute a aplicação:

```bash
python src/app.py
```

3. Digite uma pergunta ou use um dos comandos abaixo:

| Comando     | Ação                                      |
|-------------|-------------------------------------------|
| `ajuda`     | Lista os tópicos disponíveis na base      |
| `historico` | Exibe as perguntas feitas na sessão atual |
| `sair`      | Encerra o programa                        |

## Exemplo de uso

```text
------------------------------------------------------------
  TutorIA Teórica — Assistente de Informática Teórica
------------------------------------------------------------
Comandos: ajuda  |  historico  |  sair
------------------------------------------------------------

Pergunta: O que é uma Máquina de Turing?

------------------------------------------------------------
Tema: Máquina de Turing
------------------------------------------------------------
Máquina de Turing
Uma Máquina de Turing é um modelo matemático de computação...
------------------------------------------------------------
```

Perguntas fora da base recebem a resposta:

```text
Não tenho informação suficiente na base de conhecimento para responder com segurança.
```

## Tecnologias utilizadas

- Python 3;
- Markdown;
- leitura de arquivos locais;
- busca ponderada por palavras-chave.

## Cumprimento dos 6 passos do desafio

1. Documentação do agente: disponível em `docs/documentacao_agente.md`.
2. Base de conhecimento: disponível em `data/base_conhecimento.md`.
3. Prompts do agente: disponível em `docs/prompts.md`.
4. Aplicação funcional: disponível em `src/app.py`.
5. Avaliação e métricas: disponível em `docs/avaliacao_metricas.md`.
6. Pitch final: disponível em `docs/pitch.md`.

## Avaliação resumida

O assistente foi avaliado com 10 perguntas de teste cobrindo todos os temas da base, casos ambíguos e perguntas fora do escopo. O sistema de pontuação por frases compostas reduziu falsos positivos em relação à abordagem inicial de primeira palavra encontrada.

## Melhorias futuras

- Melhorar o ranqueamento das respostas por similaridade textual (TF-IDF, embeddings).
- Permitir perguntas com múltiplos temas e combinar seções na resposta.
- Criar uma interface web simples com Flask ou Streamlit.
- Ampliar a base de conhecimento com exemplos, exercícios e referências bibliográficas.
- Salvar o histórico de perguntas em arquivo para análise de uso posterior.

## Autor

Projeto desenvolvido por Artur como parte de um desafio de portfólio acadêmico.

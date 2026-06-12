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

- Carrega uma base de conhecimento local.
- Recebe perguntas pelo terminal.
- Identifica palavras-chave relacionadas aos temas cadastrados.
- Retorna a seção correspondente da base.
- Informa quando não há informação suficiente para responder com segurança.
- Permite encerrar a conversa digitando `sair`.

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

3. Digite uma pergunta ou use `sair` para encerrar.

## Exemplo de uso

```text
Pergunta: O que é uma Máquina de Turing?

Resposta:
Máquina de Turing
Uma Máquina de Turing é um modelo matemático de computação...
```

Perguntas fora da base recebem a resposta:

```text
Não tenho informação suficiente na base de conhecimento para responder com segurança.
```

## Tecnologias utilizadas

- Python 3;
- Markdown;
- leitura de arquivos locais;
- busca simples por palavras-chave.

## Cumprimento dos 6 passos do desafio

1. Documentação do agente: disponível em `docs/documentacao_agente.md`.
2. Base de conhecimento: disponível em `data/base_conhecimento.md`.
3. Prompts do agente: disponível em `docs/prompts.md`.
4. Aplicação funcional: disponível em `src/app.py`.
5. Avaliação e métricas: disponível em `docs/avaliacao_metricas.md`.
6. Pitch final: disponível em `docs/pitch.md`.

## Avaliação resumida

O assistente foi avaliado com perguntas de teste sobre os principais temas da base. Ele responde corretamente quando identifica assuntos cadastrados e recusa perguntas fora do escopo, como "O que é autômato com pilha?".

## Melhorias futuras

- Melhorar o ranqueamento das respostas por similaridade textual.
- Permitir perguntas com múltiplos temas.
- Criar uma interface web simples.
- Ampliar a base de conhecimento com mais exemplos e exercícios.
- Registrar histórico de perguntas para análise de uso.

## Autor

Projeto desenvolvido por Artur como parte de um desafio de portfólio acadêmico.

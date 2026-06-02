# Documentação do Agente - TutorIA Teórica

## O que é o TutorIA Teórica

TutorIA Teórica é um assistente virtual simples voltado ao estudo de Informática Teórica. Ele consulta uma base de conhecimento local e retorna explicações objetivas sobre temas básicos de computabilidade.

## Para quem ele serve

O agente serve para estudantes de cursos de computação que estão revisando conceitos introdutórios de Informática Teórica, especialmente Máquinas de Turing, decidibilidade, reconhecibilidade, reduções e propriedades de fechamento.

## Problema que ele resolve

Estudantes costumam ter dificuldade para revisar rapidamente conceitos formais. O TutorIA Teórica oferece respostas curtas, diretas e baseadas em um material local, ajudando na revisão sem depender de internet ou de APIs externas.

## Comportamento esperado

O agente deve:

- responder com linguagem simples, clara e acadêmica;
- usar somente informações presentes na base de conhecimento;
- evitar respostas longas demais;
- não inventar conceitos, exemplos ou definições;
- reconhecer perguntas fora do escopo;
- informar quando não houver base suficiente para responder.

## Limitações

O TutorIA Teórica é um protótipo. Ele identifica assuntos por palavras-chave e retorna seções da base de conhecimento. Por isso, pode não compreender perguntas muito ambíguas, muito longas ou com termos que não estejam previstos no código.

Ele também não substitui livros, aulas ou orientação de professores. Seu papel é apoiar uma revisão inicial.

## Quando o agente deve dizer que não sabe responder

O agente deve responder com a mensagem padrão quando:

- a pergunta tratar de um tema que não aparece na base;
- não houver palavras-chave suficientes para identificar o assunto;
- a pergunta pedir exemplos, provas ou detalhes que não estejam documentados;
- a pergunta estiver fora de Informática Teórica ou fora dos tópicos cadastrados.

Mensagem padrão:

```text
Não tenho informação suficiente na base de conhecimento para responder com segurança.
```

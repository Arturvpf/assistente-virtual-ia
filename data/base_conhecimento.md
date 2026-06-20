# Base de Conhecimento - TutorIA Teórica

## Máquina de Turing

Uma Máquina de Turing é um modelo matemático de computação usado para representar algoritmos. Ela possui uma fita infinita dividida em células, uma cabeça de leitura e escrita, um conjunto finito de estados e uma função de transição. A máquina lê um símbolo da fita, muda de estado, escreve um símbolo e move a cabeça para a esquerda ou para a direita.

A Máquina de Turing é o modelo de computação mais poderoso que conhecemos. Qualquer algoritmo pode ser descrito por uma Máquina de Turing.

Esse modelo é importante porque ajuda a estudar quais problemas podem ou não ser resolvidos por algoritmos. Se um problema não pode ser resolvido por uma Máquina de Turing, não pode ser resolvido por nenhum computador.

## Linguagem decidível

Uma linguagem é decidível quando existe uma Máquina de Turing que sempre para e responde corretamente se uma entrada pertence ou não pertence a essa linguagem.

Em outras palavras, para toda entrada, a máquina aceita ou rejeita em tempo finito. Linguagens decidíveis também são chamadas de linguagens recursivas.

Exemplo: a linguagem de todos os números primos é decidível, pois existe um algoritmo que sempre termina e decide se um número é primo.

## Linguagem reconhecível

Uma linguagem é reconhecível quando existe uma Máquina de Turing que aceita toda entrada que pertence à linguagem. Para entradas que não pertencem à linguagem, a máquina pode rejeitar ou pode executar para sempre sem parar.

Linguagens reconhecíveis também são chamadas de linguagens recursivamente enumeráveis, ou RE.

Toda linguagem decidível é reconhecível, mas nem toda linguagem reconhecível é decidível.

## Co-reconhecibilidade

Uma linguagem é co-reconhecível quando o seu complemento é reconhecível. Isso significa que existe uma Máquina de Turing capaz de reconhecer as entradas que não pertencem à linguagem original.

Uma linguagem é co-reconhecível se, e somente se, o seu complemento é reconhecível. Esse conceito é usado junto com a reconhecibilidade para determinar se uma linguagem é decidível: uma linguagem é decidível se e somente se ela é ao mesmo tempo reconhecível e co-reconhecível.

## Relação entre decidível e reconhecível

Toda linguagem decidível é reconhecível, porque uma máquina que sempre para também consegue aceitar corretamente as entradas da linguagem.

Uma linguagem é decidível se, e somente se, ela é reconhecível e co-reconhecível. Ou seja, a linguagem e seu complemento precisam ser reconhecíveis ao mesmo tempo.

Nem toda linguagem reconhecível é decidível, pois uma Máquina de Turing pode entrar em loop infinito para entradas fora da linguagem.

## Redução por mapeamento

Uma redução por mapeamento transforma instâncias de um problema em instâncias de outro problema por meio de uma função computável. Se uma linguagem A pode ser reduzida por mapeamento a uma linguagem B, escrevemos A <=m B.

Essa técnica é usada para comparar a dificuldade de problemas:

- Se A <=m B e B é decidível, então A também é decidível.
- Se A <=m B e A não é decidível, então B também não pode ser decidível.
- Se A <=m B e B é reconhecível, então A também é reconhecível.

Reduções por mapeamento são a principal ferramenta para provar que novos problemas são indecidíveis, partindo de um problema já conhecido como indecidível.

## Teorema de Rice

O Teorema de Rice afirma que toda propriedade semântica não trivial das linguagens reconhecidas por Máquinas de Turing é indecidível.

Uma propriedade é semântica quando depende da linguagem reconhecida pela máquina, e não da forma como a máquina foi construída. Ela é não trivial quando vale para algumas linguagens reconhecíveis, mas não vale para todas.

Consequência prática: não existe algoritmo capaz de verificar propriedades como "a linguagem desta máquina é vazia?", "esta máquina reconhece uma linguagem regular?", ou "esta máquina aceita alguma entrada?".

O Problema da Parada (Halting Problem) é um exemplo clássico de problema indecidível: não existe algoritmo que decida, para toda Máquina de Turing M e entrada w, se M para ao processar w. Esse problema serviu de base histórica para provar a indecidibilidade de muitos outros problemas.

## Fechamento de classes

Uma classe de linguagens é fechada por uma operação quando aplicar essa operação a linguagens da classe sempre gera outra linguagem da mesma classe.

Linguagens decidíveis são fechadas por: união, interseção, complemento, diferença e concatenação.

Linguagens reconhecíveis são fechadas por: união, interseção, concatenação e estrela de Kleene. Em geral, linguagens reconhecíveis não são fechadas por complemento. Se uma linguagem reconhecível e seu complemento também for reconhecível, então a linguagem é decidível.

Em resumo: decidíveis são fechadas por complemento, reconhecíveis não são.

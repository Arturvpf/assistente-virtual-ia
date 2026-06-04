# Base de Conhecimento - TutorIA Teórica

## Máquina de Turing

Uma Máquina de Turing é um modelo matemático de computação usado para representar algoritmos. Ela possui uma fita dividida em células, uma cabeça de leitura e escrita, um conjunto finito de estados e uma função de transição. A máquina lê um símbolo da fita, muda de estado, escreve um símbolo e move a cabeça para a esquerda ou para a direita.

Esse modelo é importante porque ajuda a estudar quais problemas podem ou não ser resolvidos por algoritmos.

## Linguagem decidível

Uma linguagem é decidível quando existe uma Máquina de Turing que sempre para e responde corretamente se uma entrada pertence ou não pertence a essa linguagem.

Em outras palavras, para toda entrada, a máquina aceita ou rejeita em tempo finito. Linguagens decidíveis também são chamadas de linguagens recursivas.

## Linguagem reconhecível

Uma linguagem é reconhecível quando existe uma Máquina de Turing que aceita toda entrada que pertence à linguagem. Para entradas que não pertencem à linguagem, a máquina pode rejeitar ou pode executar para sempre.

Linguagens reconhecíveis também são chamadas de linguagens recursivamente enumeráveis, ou RE.

## Co-reconhecibilidade

Uma linguagem é co-reconhecível quando o seu complemento é reconhecível. Isso significa que existe uma Máquina de Turing capaz de reconhecer as entradas que não pertencem à linguagem original.

Esse conceito é usado para comparar uma linguagem com o comportamento de seu complemento.

## Relação entre decidível e reconhecível

Toda linguagem decidível é reconhecível, porque uma máquina que sempre para também consegue aceitar corretamente as entradas da linguagem.

Uma linguagem é decidível se, e somente se, ela é reconhecível e co-reconhecível. Ou seja, a linguagem e seu complemento precisam ser reconhecíveis.

Nem toda linguagem reconhecível é decidível, pois uma Máquina de Turing pode entrar em loop para entradas fora da linguagem.

## Redução por mapeamento

Uma redução por mapeamento transforma instâncias de um problema em instâncias de outro problema por meio de uma função computável. Se uma linguagem A pode ser reduzida por mapeamento a uma linguagem B, escrevemos A <=m B.

Essa técnica é usada para comparar a dificuldade de problemas. Se A <=m B e B é decidível, então A também é decidível. Se A <=m B e A não é decidível, então B não pode ser decidível.

## Teorema de Rice

O Teorema de Rice afirma que toda propriedade semântica não trivial das linguagens reconhecidas por Máquinas de Turing é indecidível.

Uma propriedade é semântica quando depende da linguagem reconhecida pela máquina, e não da forma como a máquina foi escrita. Ela é não trivial quando vale para algumas linguagens reconhecíveis, mas não vale para todas.

## Fechamento de classes

Uma classe de linguagens é fechada por uma operação quando aplicar essa operação a linguagens da classe sempre gera outra linguagem da mesma classe.

Linguagens decidíveis são fechadas por união, interseção, complemento, diferença e concatenação.

Linguagens reconhecíveis são fechadas por união, interseção, concatenação e estrela de Kleene. Em geral, linguagens reconhecíveis não são fechadas por complemento. Se uma linguagem reconhecível e seu complemento também for reconhecível, então a linguagem é decidível.

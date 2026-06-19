import sys
from pathlib import Path
import re
import unicodedata

# Ensure consistent UTF-8 output regardless of the Windows terminal codepage
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MENSAGEM_PADRAO = (
    "Não tenho informação suficiente na base de conhecimento para responder com segurança."
)

SEPARADOR = "-" * 60

# Generic single-word keywords like "diferenca", "classes" and standalone
# "complemento" were triggering Fechamento de classes for unrelated questions
# (e.g. "qual a diferença entre autômatos?"). Replaced with compound phrases.
TOPICOS = {
    "Maquina de Turing": [
        "maquina de turing",
        "turing",
        "modelo matematico",
        "fita",
        "cabeca de leitura",
        "funcao de transicao",
    ],
    "Linguagem decidivel": [
        "linguagem decidivel",
        "decidivel",
        "recursiva",
        "sempre para",
        "aceita ou rejeita",
    ],
    "Linguagem reconhecivel": [
        "linguagem reconhecivel",
        "reconhecivel",
        "recursivamente enumeravel",
        "linguagens reconheciveis",
    ],
    "Co-reconhecibilidade": [
        "co-reconhecibilidade",
        "co reconhecibilidade",
        "co-reconhecivel",
        "co reconhecivel",
        "complemento reconhecivel",
        "complemento e reconhecivel",
    ],
    "Relacao entre decidivel e reconhecivel": [
        "relacao entre decidivel e reconhecivel",
        "decidivel e reconhecivel",
        "reconhecivel e co-reconhecivel",
        "reconhecivel e co reconhecivel",
        "toda linguagem decidivel",
        "nem toda linguagem reconhecivel",
        "diferenca entre decidivel e reconhecivel",
    ],
    "Reducao por mapeamento": [
        "reducao por mapeamento",
        "reducoes por mapeamento",
        "mapeamento",
        "<=m",
        "funcao computavel",
        "comparar a dificuldade",
    ],
    "Teorema de Rice": [
        "teorema de rice",
        "rice",
        "propriedade semantica",
        "nao trivial",
        "indecidivel",
        "problema da parada",
        "halting problem",
    ],
    "Fechamento de classes": [
        "fechamento de classes",
        "fechamento de linguagens",
        "fechada por complemento",
        "fechada por uniao",
        "fechada por intersecao",
        "fechada por concatenacao",
        "fechamento",
        "fechada",
        "fechado",
        "uniao",
        "intersecao",
        "concatenacao",
        "estrela de kleene",
    ],
}

TOPICOS_LEGIVEL = {
    "Maquina de Turing": "Máquina de Turing",
    "Linguagem decidivel": "Linguagem Decidível",
    "Linguagem reconhecivel": "Linguagem Reconhecível",
    "Co-reconhecibilidade": "Co-reconhecibilidade",
    "Relacao entre decidivel e reconhecivel": "Relação entre Decidível e Reconhecível",
    "Reducao por mapeamento": "Redução por Mapeamento",
    "Teorema de Rice": "Teorema de Rice",
    "Fechamento de classes": "Fechamento de Classes",
}

COMANDOS = ("sair", "ajuda", "topicos", "help", "historico")


def normalizar(texto):
    texto = texto.lower()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    texto = re.sub(r"\s+", " ", texto)
    return texto.strip()


def carregar_base(caminho_base):
    conteudo = caminho_base.read_text(encoding="utf-8")
    secoes = {}
    titulo_atual = None
    linhas_atuais = []

    for linha in conteudo.splitlines():
        if linha.startswith("## "):
            if titulo_atual:
                secoes[normalizar(titulo_atual)] = "\n".join(linhas_atuais).strip()
            titulo_atual = linha.replace("## ", "", 1).strip()
            linhas_atuais = [titulo_atual, ""]
        elif titulo_atual:
            linhas_atuais.append(linha)

    if titulo_atual:
        secoes[normalizar(titulo_atual)] = "\n".join(linhas_atuais).strip()

    return secoes


def pontuar_topico(pergunta_normalizada, palavras_chave):
    pontuacao = 0
    for palavra in palavras_chave:
        palavra_normalizada = normalizar(palavra)
        if palavra_normalizada in pergunta_normalizada:
            # Longer phrases score higher than single words
            pontuacao += 1 + len(palavra_normalizada.split())
    return pontuacao


def encontrar_resposta(pergunta, secoes):
    """Return (topic_key, answer). topic_key is None when out of scope."""
    pergunta_normalizada = normalizar(pergunta)
    melhor_topico = None
    melhor_pontuacao = 0

    for topico, palavras_chave in TOPICOS.items():
        pontuacao = pontuar_topico(pergunta_normalizada, palavras_chave)
        if pontuacao > melhor_pontuacao:
            melhor_topico = topico
            melhor_pontuacao = pontuacao

    if not melhor_topico:
        return None, MENSAGEM_PADRAO

    conteudo = secoes.get(normalizar(melhor_topico), MENSAGEM_PADRAO)
    return melhor_topico, conteudo


def listar_topicos():
    print("\nTópicos disponíveis na base de conhecimento:")
    for nome in TOPICOS_LEGIVEL.values():
        print(f"  - {nome}")


def exibir_historico(historico):
    if not historico:
        print("\nNenhuma pergunta feita ainda nesta sessão.")
        return
    print(f"\nHistórico da sessão ({len(historico)} pergunta(s)):")
    for i, (pergunta, topico) in enumerate(historico, 1):
        rotulo = TOPICOS_LEGIVEL.get(topico, "Fora do escopo") if topico else "Fora do escopo"
        print(f"  {i}. {pergunta}")
        print(f"     -> {rotulo}")


def main():
    raiz_projeto = Path(__file__).resolve().parent.parent
    caminho_base = raiz_projeto / "data" / "base_conhecimento.md"

    if not caminho_base.exists():
        print("Erro: base de conhecimento não encontrada em data/base_conhecimento.md")
        return

    secoes = carregar_base(caminho_base)

    print(SEPARADOR)
    print("  TutorIA Teórica — Assistente de Informática Teórica")
    print(SEPARADOR)
    print("Comandos: ajuda  |  historico  |  sair")
    print(SEPARADOR)

    historico = []

    try:
        while True:
            pergunta = input("\nPergunta: ").strip()

            if not pergunta:
                continue

            comando = normalizar(pergunta)

            if comando == "sair":
                print("\nAté logo! Bons estudos.")
                break

            if comando in ("ajuda", "topicos", "help"):
                listar_topicos()
                continue

            if comando == "historico":
                exibir_historico(historico)
                continue

            topico, resposta = encontrar_resposta(pergunta, secoes)
            historico.append((pergunta, topico))

            print()
            print(SEPARADOR)
            if topico:
                print(f"Tema: {TOPICOS_LEGIVEL.get(topico, topico)}")
                print(SEPARADOR)
            print(resposta)
            print(SEPARADOR)

    except KeyboardInterrupt:
        print("\n\nPrograma encerrado. Até logo!")


if __name__ == "__main__":
    main()

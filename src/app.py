from pathlib import Path
import re
import unicodedata


MENSAGEM_PADRAO = (
    "Não tenho informação suficiente na base de conhecimento para responder com segurança."
)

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
    ],
    "Relacao entre decidivel e reconhecivel": [
        "relacao entre decidivel e reconhecivel",
        "decidivel e reconhecivel",
        "reconhecivel e co-reconhecivel",
        "reconhecivel e co reconhecivel",
        "toda linguagem decidivel",
        "nem toda linguagem reconhecivel",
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
    ],
    "Fechamento de classes": [
        "fechamento",
        "fechada",
        "fechado",
        "classes",
        "complemento",
        "uniao",
        "intersecao",
        "diferenca",
        "concatenacao",
        "estrela de kleene",
    ],
}


def normalizar(texto):
    texto = texto.lower()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(caractere for caractere in texto if unicodedata.category(caractere) != "Mn")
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
            pontuacao += 1 + len(palavra_normalizada.split())

    return pontuacao


def encontrar_resposta(pergunta, secoes):
    pergunta_normalizada = normalizar(pergunta)
    melhor_topico = None
    melhor_pontuacao = 0

    for topico, palavras_chave in TOPICOS.items():
        pontuacao = pontuar_topico(pergunta_normalizada, palavras_chave)

        if pontuacao > melhor_pontuacao:
            melhor_topico = topico
            melhor_pontuacao = pontuacao

    if not melhor_topico:
        return MENSAGEM_PADRAO

    return secoes.get(normalizar(melhor_topico), MENSAGEM_PADRAO)


def main():
    raiz_projeto = Path(__file__).resolve().parent.parent
    caminho_base = raiz_projeto / "data" / "base_conhecimento.md"

    if not caminho_base.exists():
        print("Base de conhecimento não encontrada.")
        return

    secoes = carregar_base(caminho_base)

    print("TutorIA Teórica")
    print("Digite sua pergunta sobre Informática Teórica ou 'sair' para encerrar.")

    while True:
        pergunta = input("\nPergunta: ").strip()

        if normalizar(pergunta) == "sair":
            print("Até logo! Bons estudos.")
            break

        if not pergunta:
            print(MENSAGEM_PADRAO)
            continue

        print("\nResposta:")
        print(encontrar_resposta(pergunta, secoes))


if __name__ == "__main__":
    main()

from pathlib import Path

MENSAGEM_PADRAO = (
    "Não tenho informação suficiente na base de conhecimento para responder com segurança."
)

TOPICOS = {
    "Maquina de Turing": [
        "turing",
        "maquina de turing",
        "fita",
        "cabeca de leitura",
        "funcao de transicao",
    ],
    "Linguagem decidivel": [
        "decidivel",
        "linguagem decidivel",
        "recursiva",
        "sempre para",
    ],
    "Linguagem reconhecivel": [
        "reconhecivel",
        "linguagem reconhecivel",
        "recursivamente enumeravel",
    ],
    "Co-reconhecibilidade": [
        "co-reconhecivel",
        "co reconhecivel",
        "co-reconhecibilidade",
        "complemento reconhecivel",
    ],
    "Relacao entre decidivel e reconhecivel": [
        "decidivel e reconhecivel",
        "toda linguagem decidivel",
    ],
    "Reducao por mapeamento": [
        "reducao por mapeamento",
        "mapeamento",
        "<=m",
        "funcao computavel",
    ],
    "Teorema de Rice": [
        "teorema de rice",
        "rice",
        "propriedade semantica",
    ],
    "Fechamento de classes": [
        "fechamento",
        "fechada",
        "complemento",
        "uniao",
        "intersecao",
        "concatenacao",
    ],
}


def carregar_base(caminho_base):
    conteudo = caminho_base.read_text(encoding="utf-8")
    secoes = {}
    titulo_atual = None
    linhas_atuais = []

    for linha in conteudo.splitlines():
        if linha.startswith("## "):
            if titulo_atual:
                secoes[titulo_atual.lower()] = "\n".join(linhas_atuais).strip()
            titulo_atual = linha.replace("## ", "", 1).strip()
            linhas_atuais = [titulo_atual, ""]
        elif titulo_atual:
            linhas_atuais.append(linha)

    if titulo_atual:
        secoes[titulo_atual.lower()] = "\n".join(linhas_atuais).strip()

    return secoes


def encontrar_resposta(pergunta, secoes):
    pergunta_lower = pergunta.lower()

    for topico, palavras_chave in TOPICOS.items():
        for palavra in palavras_chave:
            if palavra in pergunta_lower:
                return secoes.get(topico.lower(), MENSAGEM_PADRAO)

    return MENSAGEM_PADRAO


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

        if pergunta.lower() == "sair":
            print("Até logo! Bons estudos.")
            break

        if not pergunta:
            print(MENSAGEM_PADRAO)
            continue

        print("\nResposta:")
        print(encontrar_resposta(pergunta, secoes))


if __name__ == "__main__":
    main()

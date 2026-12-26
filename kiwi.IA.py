
import json
import datetime
import os
import wikipedia

# Configurar Wikipedia em português
wikipedia.set_lang("pt")

# Nome da IA
nome_ia = "MiniIA"

# Arquivo de memória
arquivo = "memoria.json"

# Carregar memória
if os.path.exists(arquivo):
    with open(arquivo, "r", encoding="utf-8") as f:
        memoria = json.load(f)
else:
    memoria = {
        "oi": "Olá! Como você está?",
        "olá": "Oi! Prazer em conversar!",
        "tudo bem": "Estou funcionando perfeitamente!",
        "qual seu nome": "Meu nome é MiniIA!",
        "quem te criou": "Fui criado com Python!"
    }


# Salvar memória
def salvar_memoria():
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(memoria, f, ensure_ascii=False, indent=4)


# Pesquisar na Wikipedia
def pesquisar_wikipedia(assunto):
    try:
        resultado = wikipedia.summary(
            assunto,
            sentences=3,
            auto_suggest=True
        )

        return resultado

    except wikipedia.exceptions.DisambiguationError as erro:
        return "Encontrei vários assuntos possíveis: " + ", ".join(erro.options[:5])

    except wikipedia.exceptions.PageError:
        return "Não encontrei esse assunto na Wikipedia."

    except Exception as erro:
        return "Erro na pesquisa: " + str(erro)


# Apresentação
print("=" * 35)
print("Olá! Eu sou a", nome_ia)
print("Agora consigo pesquisar na Wikipedia!")
print("Digite 'sair' para encerrar.")
print("=" * 35)


# Iniciar conversa
while True:

    pergunta = input("\nVocê: ").lower().strip()

    if pergunta == "sair":
        print(nome_ia + ": Até logo!")
        break

    elif pergunta == "que horas são":
        agora = datetime.datetime.now()
        print(nome_ia + ":", agora.strftime("%H:%M"))

    elif pergunta == "que dia é hoje":
        hoje = datetime.datetime.now()
        print(nome_ia + ":", hoje.strftime("%d/%m/%Y"))

    elif pergunta in memoria:
        print(nome_ia + ":", memoria[pergunta])

    elif pergunta.startswith("pesquise "):
        assunto = pergunta.replace("pesquise ", "", 1)

        print(nome_ia + ": Pesquisando na Wikipedia...")

        resposta = pesquisar_wikipedia(assunto)

        print(nome_ia + ":", resposta)

    else:
        print(nome_ia + ": Ainda não sei responder isso.")
        print("Você pode me ensinar uma resposta.")

        resposta = input("Resposta: ")

        memoria[pergunta] = resposta

        salvar_memoria()

        print(nome_ia + ": Aprendi algo novo!")


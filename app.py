# Permite trabalhar com caminhos, diretórios
# e recursos do sistema operacional.
import os

# Permite obter a data e a hora atuais.
from datetime import datetime

# Importa os recursos utilizados pelo Flask.
from flask import Flask, jsonify, render_template

# Cria a aplicação Flask.
app = Flask(__name__)

# Diretório utilizado para armazenar
# os dados da aplicação.
DIRETORIO_DADOS = "/dados"

# Monta o caminho completo do arquivo.
ARQUIVO_HISTORICO = os.path.join(
    DIRETORIO_DADOS,
    "historico.txt"
)

# Garante que o diretório exista.
# Se ele já existir, não ocorre erro.
os.makedirs(
    DIRETORIO_DADOS,
    exist_ok=True
)

# Função responsável por registrar
# uma mensagem no histórico.
def registrar_evento(mensagem):

    # Obtém data e hora atuais.
    momento = datetime.now().strftime(
        "%d/%m/%Y %H:%M:%S"
    )

    # Abre o arquivo no modo "a".
    with open(
        ARQUIVO_HISTORICO,
        "a",
        encoding="utf-8"
    ) as arquivo:

        # Acrescenta uma nova linha.
        arquivo.write(
            f"{momento} - {mensagem}\n"
        )

# Define a rota principal.
@app.route("/")
def home():

    # Registra que alguém acessou a página.
    registrar_evento(
        "Pagina principal acessada"
    )

    # Exibe o HTML.
    return render_template("index.html")


@app.route("/api/status")
def status():

    # Registra a consulta realizada.
    registrar_evento(
        "API de status consultada"
    )

    # Retorna os dados em JSON.
    return jsonify({
        "aplicacao": "LabStatus",
        "status": "online"
    })


# Rota utilizada para consultar
# os registros armazenados.
@app.route("/historico")
def historico():

    # Verifica se o arquivo existe.
    if not os.path.exists(
        ARQUIVO_HISTORICO
    ):
        # Se ainda não existir,
        # devolve uma lista vazia.
        return jsonify([])

    # Abre o arquivo somente para leitura.
    with open(
        ARQUIVO_HISTORICO,
        "r",
        encoding="utf-8"
    ) as arquivo:

        # Lê todas as linhas.
        linhas = arquivo.readlines()

    # Remove a quebra de linha
    # existente no final de cada registro.
    registros = [
        linha.strip()
        for linha in linhas
    ]

    # Devolve o histórico em JSON.
    return jsonify(registros)



# Executa este bloco somente quando app.py for iniciado diretamente.
if __name__ == "__main__":
    # 0.0.0.0 permite receber conexões encaminhadas pelo Docker.
    # A aplicação utilizará internamente a porta 5000.
    app.run(host="0.0.0.0", port=5000, debug=False)

    # Este bloco é executado quando
# app.py é iniciado diretamente.
if __name__ == "__main__":

    # Registra a inicialização.
    registrar_evento(
        "Aplicacao iniciada"
    )

    # Inicia o Flask.
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
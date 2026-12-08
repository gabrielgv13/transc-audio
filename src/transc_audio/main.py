import os
import tempfile

from flask import Flask, render_template, request
import psycopg
import whisper

app = Flask(__name__)
model = whisper.load_model("small")
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "transc-audio",
    "user": "app-persistence",
    "password": "abacate10",
}


def transcrever_audio(bytes_audio: bytes, extensao: str) -> str:
    """Transcreve os bytes usando um arquivo temporário para o Whisper."""
    with tempfile.TemporaryDirectory() as pasta_temp:
        caminho_audio = os.path.join(pasta_temp, f"audio{extensao}")
        with open(caminho_audio, "wb") as arquivo_temp:
            arquivo_temp.write(bytes_audio)

        resultado = model.transcribe(caminho_audio, language="pt")

    return resultado["text"]


def salvar_transcricao(nome_arquivo: str, bytes_audio: bytes, texto: str) -> None:
    """Salva o áudio e sua transcrição na mesma linha do PostgreSQL."""
    with psycopg.connect(**DB_CONFIG) as conexao:
        conexao.execute(
            """
            INSERT INTO transcriptions (filename, audio, transcription)
            VALUES (%s, %s, %s)
            """,
            (nome_arquivo, bytes_audio, texto),
        )

@app.get("/")
def pagina_inicial():
    return render_template('index.html')


@app.post("/transcribe")
def transcrever():
    arquivo_enviado = request.files.get("audioFile")
    if arquivo_enviado is None or arquivo_enviado.filename == "":
        return render_template("index.html", error="Selecione um arquivo de áudio."), 400

    nome_arquivo = arquivo_enviado.filename
    extensao = os.path.splitext(nome_arquivo)[1] or ".audio"
    bytes_audio = arquivo_enviado.read()

    texto = transcrever_audio(bytes_audio, extensao)
    salvar_transcricao(nome_arquivo, bytes_audio, texto)

    return render_template("index.html", transc=texto)


def iniciar_app() -> None:
    app.run(debug=True)


if __name__ == "__main__":
    iniciar_app()

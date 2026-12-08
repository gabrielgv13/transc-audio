import os
import tempfile

from flask import Flask, render_template, request
import whisper

app = Flask(__name__)
model = whisper.load_model("small")


@app.get('/')
def pagina_inicial():
    return render_template('index.html')


@app.post('/transcribe')
def transcrever():
    arquivo_audio = request.files['audioFile']
    extensao = os.path.splitext(arquivo_audio.filename)[1] or '.audio'

    with tempfile.NamedTemporaryFile(delete=False, suffix=extensao) as arquivo_temp:
        arquivo_audio.save(arquivo_temp.name)
        caminho_temp = arquivo_temp.name

    try:
        resultado = model.transcribe(caminho_temp, language='pt')
        return render_template('index.html', transc=resultado['text'])
    finally:
        os.remove(caminho_temp)


if __name__ == '__main__':
    app.run(debug=True)

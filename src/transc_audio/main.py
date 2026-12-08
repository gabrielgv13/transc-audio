import os
import tempfile

from flask import Flask, render_template, request
import whisper

app = Flask(__name__)
model = whisper.load_model("small")

@app.get('/')
def index():
    return render_template('index.html')

@app.post('/transcribe')
def transcribe():
    audio = request.files['audioFile']
    suffix = os.path.splitext(audio.filename)[1] or '.audio'
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp:
        audio.save(temp.name)
        temp_path = temp.name
    try:
        result = model.transcribe(temp_path, language='pt')
        return render_template('index.html', transc=result['text'])
    finally:
        os.remove(temp_path)

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, render_template_string, send_from_directory
import os

app = Flask(__name__)

PASTA = os.path.expanduser(
    "~/storage/shared/CLAXFGMZ_MUSIC"
)

@app.route("/")
def inicio():
    musicas = [
        f for f in os.listdir(PASTA)
        if f.lower().endswith(".mp3")
    ]

    return render_template_string("""
    <h1>🎵 CLAXFGMz MUSIC</h1>
    <h2>As minhas músicas</h2>

    {% for musica in musicas %}
        <h3>{{ musica }}</h3>
        <audio controls>
            <source src="/musica/{{ musica }}" type="audio/mpeg">
        </audio>
        <br>
        <a href="/baixar/{{ musica }}">Baixar música</a>
        <hr>
    {% endfor %}
    """, musicas=musicas)

@app.route("/musica/<path:nome>")
def tocar(nome):
    return send_from_directory(PASTA, nome)

@app.route("/baixar/<path:nome>")
def baixar(nome):
    return send_from_directory(
        PASTA, nome, as_attachment=True
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


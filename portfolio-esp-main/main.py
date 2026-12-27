# Import
from flask import Flask, render_template, request

app = Flask(__name__)

# Datos de cada habilidad. La clave es el valor que envía el botón.
# Cambia los textos y los enlaces por los tuyos.
SKILLS = {
    "python": {
        "name": "Python",
        "icon": "python.png",
        "info": "Python Devs",
        "project_img": "EoUW-img.png",
        "link": "https://draegor1223yt.github.io/Draegor-Studios/games.html",
    },
    "db": {
        "name": "SQL",
        "icon": "db.webp",
        "info": "FS Web Designing",
        "project_img": "FS-Web-Designing-img.png",
        "link": "https://draegor1223yt.github.io/Draegor-Studios/",
    },
}


# Página principal + habilidades dinámicas
@app.route("/", methods=["GET", "POST"])
def index():
    selected = None
    if request.method == "POST":
        # El botón pulsado envía name="skill" y value="python", "discord"...
        selected = SKILLS.get(request.form.get("skill"))
    return render_template("index.html", skills=SKILLS, selected=selected)


# Formulario de contacto: los datos se guardan en variables
@app.route("/feedback", methods=["POST"])
def feedback():
    email = request.form.get("email")
    text = request.form.get("text")
    print(f"Email: {email}\nComentario: {text}")  # comprobación en la consola
    return render_template(
        "index.html",
        skills=SKILLS,
        selected=None,
        sent=True,
        email=email,
        text=text,
    )


if __name__ == "__main__":
    app.run(debug=True)

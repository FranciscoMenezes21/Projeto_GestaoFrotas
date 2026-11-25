from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        matricula = request.form["matricula"]  #se usar request.form.get("matricula") se não fosse encontrado devolveria None, mas como é obrigatório, não há necessidade de usar get
        marca = request.form["marca"]
        modelo = request.form["modelo"]
        quilometros = request.form["quilometros"]
        print(f"Recebido -> Matricula: {matricula}, Marca: {marca}, Modelo: {modelo}, Quilometros: {quilometros} km")

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
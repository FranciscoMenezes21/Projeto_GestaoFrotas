from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///frota.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False 
db = SQLAlchemy(app)

class Veiculo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    matricula = db.Column(db.String(20), unique=True, nullable=False)
    marca = db.Column(db.String(50), nullable=False)
    modelo = db.Column(db.String(50), nullable=False)
    quilometros = db.Column(db.Integer, default=0)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        matricula = request.form["matricula"]  #se usar request.form.get("matricula") se não fosse encontrado devolveria None, mas como é obrigatório, não há necessidade de usar get
        marca = request.form["marca"]
        modelo = request.form["modelo"]
        quilometros = request.form["quilometros"]

        veiculo = Veiculo(matricula=matricula, marca=marca, modelo=modelo, quilometros=quilometros)
        db.session.add(veiculo)
        db.session.commit()
        print(f"Veículo {matricula} adicionado com sucesso!")

    veiculos = Veiculo.query.all()

    return render_template("index.html", veiculos=veiculos)

if __name__ == "__main__":
  with app.app_context():
    db.create_all()
app.run(debug=True)
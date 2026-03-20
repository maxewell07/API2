
app = Flask(__name__)
from flask import Flask, jsonify

livros = [
    {"id": 1, "nome": "senhorm dos aneis"},
    {"id": 2, "nome": "revoluçao dos bixos"},
    {"id": 3, "nome": "capitao cueca"}
]

@app.route("/livros", methods=["GET"])
def home():
    return jsonify({"mensagem": "API de livros - Acesse/livros"})

@app.route("/livros", methods=["GET"])
def livros(): 
    return jsonify (livros)

if __name__ == "__main__":
 app.run(port=5001)
from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Lista de registros em memória (no futuro conectamos ao Postgres)
registros = []

@app.route("/retirada", methods=["POST"])
def retirada():
    data = request.json
    registro = {
        "funcionario": data["funcionario"],
        "ferramenta": data["ferramenta"],
        "retirada": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "devolucao": None
    }
    registros.append(registro)
    return jsonify({"msg": "Retirada registrada", "registro": registro})

@app.route("/devolucao", methods=["POST"])
def devolucao():
    data = request.json
    for r in registros:
        if (
            r["funcionario"] == data["funcionario"]
            and r["ferramenta"] == data["ferramenta"]
            and r["devolucao"] is None
        ):
            r["devolucao"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            return jsonify({"msg": "Devolução registrada", "registro": r})
    return jsonify({"msg": "Registro não encontrado"}), 404

@app.route("/historico", methods=["GET"])
def historico():
    return jsonify(registros)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

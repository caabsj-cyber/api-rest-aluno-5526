import os
from flask import Flask, jsonify, request

SERVICE_ID = "aluno-5526"
app = Flask(__name__)
itens = {}


@app.after_request
def add_service_header(response):
    response.headers["X-Service-Id"] = SERVICE_ID
    return response


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": SERVICE_ID}), 200


@app.put("/itens/<item_id>")
def salvar_item(item_id):
    dados = request.get_json(silent=True)
    nome = dados.get("nome") if isinstance(dados, dict) else None
    if not isinstance(nome, str) or not nome.strip():
        return (
            jsonify(
                {
                    "erro": "Campo obrigatorio 'nome' ausente ou invalido.",
                    "service": SERVICE_ID,
                }
            ),
            400,
        )

    device_id = dados.get("device_id", f"{SERVICE_ID}-sensor-01")
    criado = item_id not in itens
    itens[item_id] = {
        "id": item_id,
        "nome": nome.strip(),
        "device_id": device_id,
        "valor": dados.get("valor"),
        "service": SERVICE_ID,
    }
    return jsonify(itens[item_id]), (201 if criado else 200)


@app.get("/itens/<item_id>")
def obter_item(item_id):
    item = itens.get(item_id)
    if item is None:
        return jsonify({"erro": "Item nao encontrado.", "service": SERVICE_ID}), 404
    return jsonify(item), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)

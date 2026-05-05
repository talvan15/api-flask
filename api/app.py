from flask import Flask, jsonify, request

app = Flask(__name__)

tarefas = []
contador_id = 1

error_message = {"error": "Tarefa não encontrada"}


def buscar_tarefa_por_id(id):
    return next((t for t in tarefas if t["id"] == id), None)


@app.route('/', methods=['GET'])
def home():
    return {"message": "Bem-vindo à API de Tarefas!"}


@app.route('/tarefas', methods=['GET'])
def listar_tarefas():
    return jsonify(tarefas)


@app.route('/tarefas', methods=['POST'])
def criar_tarefa():
    global contador_id

    dados = request.get_json()

    # validação do body
    if not dados or "titulo" not in dados:
        return jsonify({
            "error": "O campo 'titulo' é obrigatório"
        }), 400

    nova_tarefa = {
        "id": contador_id,
        "titulo": dados["titulo"],
        "concluida": False
    }

    tarefas.append(nova_tarefa)
    contador_id += 1

    return jsonify(nova_tarefa), 201


@app.route('/tarefas/<int:id>', methods=['GET'])
def obter_tarefa(id):
    tarefa = buscar_tarefa_por_id(id)

    if not tarefa:
        return jsonify(error_message), 404

    return jsonify(tarefa)


@app.route('/tarefas/<int:id>', methods=['PUT'])
def atualizar_tarefa(id):
    dados = request.get_json()

    if not dados:
        return jsonify({
            "error": "Envie dados para atualização"
        }), 400

    tarefa = buscar_tarefa_por_id(id)

    if not tarefa:
        return jsonify(error_message), 404

    tarefa["titulo"] = dados.get("titulo", tarefa["titulo"])
    tarefa["concluida"] = dados.get("concluida", tarefa["concluida"])

    return jsonify(tarefa)


@app.route('/tarefas/<int:id>', methods=['DELETE'])
def deletar_tarefa(id):
    global tarefas

    tarefa = buscar_tarefa_por_id(id)

    if not tarefa:
        return jsonify(error_message), 404

    tarefas = [t for t in tarefas if t["id"] != id]

    return jsonify({
        "message": "Tarefa deletada com sucesso!"
    })


if __name__ == '__main__':
    app.run(debug=True)
import os
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

email = "usuario@esoft.com"
password = "Abc123"

jogos = []



@app.route('/login', methods=['POST'])
def login():
    dados = request.get_json()

    if dados.get("email") == email and dados.get("password") == password:
        return jsonify({"token": "550e8400-e29b-41d4-a716-446655440000"}), 200
    else:
        return jsonify({"erro": "Usuário ou senha inválidos."}), 401


@app.route('/jogos', methods=['GET'])
def obter_jogos():
    return jsonify(jogos), 200


@app.route('/jogos/<int:id>', methods=['GET'])
def obter_jogo_id(id):
    for jogo in jogos:
        if jogo.get('id') == id:
            return jsonify(jogo), 200
    return jsonify({"erro": "Jogo não encontrado."}), 404


@app.route('/jogos/<int:id>', methods=['PUT'])
def editar_jogo(id):
    jogo_alterado = request.get_json()

    campos_obrigatorios = ['nome', 'tipo', 'nota', 'review']

    campos_invalidos = [campo for campo in jogo_alterado if campo not in campos_obrigatorios]
    if campos_invalidos:
        return jsonify({"erro": f"Campos inválidos: {campos_invalidos}. Permitidos: {campos_obrigatorios}"}), 400

    campos_faltando = [campo for campo in campos_obrigatorios if campo not in jogo_alterado]
    if campos_faltando:
        return jsonify({"erro": f"Campos obrigatórios faltando: {campos_faltando}"}), 400

    if not isinstance(jogo_alterado['nota'], (int, float)):
        return jsonify({"erro": "O campo 'nota' deve ser um número."}), 400

    for indice, jogo in enumerate(jogos):
        if jogo.get('id') == id:
            jogos[indice].update(jogo_alterado)
            return jsonify(jogos[indice]), 200

    return jsonify({"erro": "Jogo não encontrado."}), 404


@app.route('/jogos', methods=['POST'])
def criar_jogo():
    novo_jogo = request.get_json()

    campos_obrigatorios = ['nome', 'tipo', 'nota', 'review']
    campos_faltando = [campo for campo in campos_obrigatorios if campo not in novo_jogo]

    if campos_faltando:
        return jsonify({"erro": f"Campos obrigatórios faltando: {campos_faltando}"}), 400

    if not isinstance(novo_jogo['nota'], (int, float)):
        return jsonify({"erro": "O campo 'nota' deve ser um número."}), 400

    novo_jogo['id'] = max([jogo['id'] for jogo in jogos], default=0) + 1
    jogos.append(novo_jogo)
    return jsonify(novo_jogo), 201


@app.route('/jogos/<int:id>', methods=['DELETE'])
def excluir_jogo(id):
    for indice, jogo in enumerate(jogos):
        if jogo.get('id') == id:
            del jogos[indice]
            return jsonify({"mensagem": "Jogo deletado com sucesso!"}), 200
    return jsonify({"erro": "Jogo não encontrado."}), 404


port = int(os.environ.get("PORT", 5000))
app.run(host='0.0.0.0', port=port, debug=False)
import os
from flask import Flask, jsonify, request, session

app = Flask(__name__)
app.secret_key = "chave_secreta"  # necessário para usar session

# ──────────────────────────────────────────────
# Credenciais
# ──────────────────────────────────────────────
USER  = "admin"
SENHA = "admin123"

# ──────────────────────────────────────────────
# Dados
# ──────────────────────────────────────────────
jogos = [
    {'id': 1, 'nome': "Elden Ring", 'tipo': "RPG",     'nota': 10, 'Review': "Muito bom!"},
    {'id': 2, 'nome': "Zelda",      'tipo': "Aventura", 'nota': 10, 'Review': "Muito bom!"},
    {'id': 3, 'nome': "Pokemon",    'tipo': "Aventura", 'nota': 10, 'Review': "Muito bom!"},
]

# ──────────────────────────────────────────────
# Guarda de rotas – roda antes de qualquer requisição
# ──────────────────────────────────────────────
@app.before_request
def verificar_login():
    if request.endpoint not in ('login', 'logout') and not session.get('logado'):
        return jsonify({"erro": "Acesso negado. Faça login em POST /login"}), 401

# ──────────────────────────────────────────────
# POST /login
# ──────────────────────────────────────────────
@app.route('/login', methods=['POST'])
def login():
    dados = request.get_json()

    if dados.get("user") == USER and dados.get("senha") == SENHA:
        session['logado'] = True
        return jsonify({"mensagem": "Login realizado com sucesso!"}), 200
    else:
        return jsonify({"erro": "Usuário ou senha inválidos."}), 401

# ──────────────────────────────────────────────
# POST /logout
# ──────────────────────────────────────────────
@app.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({"mensagem": "Logout realizado com sucesso!"}), 200

# ──────────────────────────────────────────────
# Rotas – jogos
# ──────────────────────────────────────────────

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

    campos_obrigatorios = ['nome', 'tipo', 'nota', 'Review']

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

    campos_obrigatorios = ['nome', 'tipo', 'nota', 'Review']
    campos_faltando = [campo for campo in campos_obrigatorios if campo not in novo_jogo]

    if campos_faltando:
        return jsonify({"erro": f"Campos obrigatórios faltando: {campos_faltando}"}), 400

    if not isinstance(novo_jogo['nota'], (int, float)):
        return jsonify({"erro": "O campo 'nota' deve ser um número."}), 400

    novo_jogo['id'] = max(jogo['id'] for jogo in jogos) + 1
    jogos.append(novo_jogo)
    return jsonify(novo_jogo), 201


@app.route('/jogos/<int:id>', methods=['DELETE'])
def excluir_jogo(id):
    for indice, jogo in enumerate(jogos):
        if jogo.get('id') == id:
            del jogos[indice]
            return jsonify({"mensagem": "Jogo deletado com sucesso!"}), 204
    return jsonify({"erro": "Jogo não encontrado."}), 404


port = int(os.environ.get("PORT", 5000))
app.run(host='0.0.0.0', port=port, debug=False)
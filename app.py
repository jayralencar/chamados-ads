from flask import Flask, request

app = Flask(__name__)

"""
Variáveis para salvar os dados do chamado -- TEMPORÁRIO
"""
chamados = []
proximo_id = 1

"""
ROTAS da aplicação:
"""

@app.get("/")
def inicio():
    """Rota inicial da aplicação"""
    return {
        "mensagem": "API funcionando"
    }

@app.post("/chamados")
def create_chamado():
    """Salva o chamado"""

    # declara as variáveis globais
    global chamados
    global proximo_id

    # obtem o conteúdo enviado via POST --> lembrar de importar o request
    chamado = request.get_json()

    # adicionar um id ao chamado
    chamado["id"] = proximo_id

    # adiciona o novo chamado à nossa lista de chamados
    chamados.append(chamado)

    # incrementa o proximo_id
    proximo_id += 1

    return {
        "message": "Chamado criado",
        "chamado": chamado
    }, 200


@app.get("/chamados")
def get_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Rotorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
    
    return {"message": "Chamado não encontrado"}, 404

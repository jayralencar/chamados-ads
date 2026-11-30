from flask import Flask, request
from flasgger import Swagger

# criando a aplicação flask, ou seja, nossa API
app = Flask(__name__)

# criar a interface da documentação da nossa API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021"
    }
})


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
    """Cadastrar Chamado
    Esta rota cadastra os chamados na API
    ---
    parameters:
      - name: dados
        in: body
        required: true
        schema:
            type: object
            required: [titulo, descricao, solicitante, prioridade]
            properties:
                titulo:
                    type: string
                    example: Impressora sem conexão
                descricao:
                    type: string
                    example: A impressora não aparece na rede.
                solicitante:
                    type: string
                    example: Ana
                prioridade:
                    type: string
                    example: media
    responses:
      200:
        description: Chamado criado
    """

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
def read_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def read_chamado(chamado_id):
    """Rotorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
    
    return {"message": "Chamado não encontrado"}, 404

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    # 1 - Localizar o chamado que o usuário/cliente quer editar
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - obter os dados do cliente
            dados = request.get_json()

            # 3 - atualizar as informações
            dados["id"] = chamado_id
            chamados[indice] = dados

            # 4 - retornar o resultado para o cliente
            return {
                "message": "Chamado editado",
                "chamado": dados
            }, 200

    return {"message": "Chamado não encontrado"}, 404

@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    # 1 - Localizar o chamado que o usuário/cliente quer excluir
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Excluir o chamado da lista
            chamados.pop(indice)
            return {
                "message": "Chamado removido com sucesso!"
            }, 200

    return {"message": "Chamado não encontrado"}, 404

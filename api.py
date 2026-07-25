from flask import Flask, jsonify,request
from flask_cors  import CORS


app = Flask(__name__)
CORS(app)

#bando de dados local

produtos = [
     {
        "id":1,
        "nome":"notebook gamer",
         "preço":5000.00

     },
     {


        "id":2,
        "nome":"mouse gamer",
         "preço":200.00
     }   

]

#Criar o metodo GET (leitura) e a rota
@app.route('/produtos', methods=['GET'])
def listar_produtos():
    return jsonify(produtos)


app.route('/produtos/<int:id>', methods=['GET'])
def lista_produto_pelo_id(id):
    for produto in produtos:
        if produto['id'] == id:
            return jsonify(produto)
    return jsonify({'message': 'Produto não encontrado'}), 404


@app.route('/criar', methods=['POST'])
def criar_produto():
    produto_novo = request.get_json()
    produtos.append(produto_novo)
    return jsonify(produto_novo)

#criar o metodo PUT para atualizar produtos
@app.route('/atualizar/<int:id>', methods=['PUT'])
def atualizar(id):
    produto_atualizado = request.get_json()
    for produto in produtos:
        if produto['id'] == id:
            produto["nome"] = produto_atualizado["nome"]
            produto["preço"] = produto_atualizado["preço"]
            return jsonify(produto_atualizado)
    return jsonify({'mensagem': 'Produto não encontrado'}), 404


#ultimo método: DELETE
@app.route('/deletar/<int:id>', methods=['DELETE'])
def deletar(id):
    for produto in produtos:
        if produto['id'] == id:
            produtos.remove(produto)
            return jsonify({'mensagem': 'Produto deletado com sucesso'})
    return jsonify({'mensagem': 'Produto não encontrado'}), 404


#ULTIMA INTRUÇÃO E CONDICIONAL PARA O CODIGO EXECUTAR
if __name__ == '__main__':
    app.run(port=8000,host="0.0.0.0")





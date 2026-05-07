from flask import Flask, request, jsonify

app = Flask(__name__)

usuarios = []
contador_id = 1

@app.route('/usuarios', methods=['GET'])
def listar():
    return jsonify(usuarios)

@app.route('/usuarios', methods=['POST'])
def criar():
    global contador_id
    data = request.json
    data['id'] = contador_id
    contador_id += 1
    usuarios.append(data)
    return jsonify(data), 201

@app.route('/usuarios/<int:id>', methods=['PUT'])
def atualizar(id):
    data = request.json

    for usuario in usuarios:
        if usuario['id'] == id:
            usuario['nome'] = data.get('nome', usuario['nome'])
            usuario['idade'] = data.get('idade', usuario['idade'])
            return jsonify(usuario)

    return {"erro": "Usuário não encontrado"}, 404

@app.route('/usuarios/<int:id>', methods=['DELETE'])
def deletar(id):
        for usuario in usuarios:
            if usuario['id'] == id:
                usuarios.remove(usuario)
                return '', 204

        return {"erro": "Usuário não encontrado"}, 404

if __name__ == '__main__':
     app.run(debug=True)
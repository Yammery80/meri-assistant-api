from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "API de Meri Assistant funcionando"

@app.route('/guardar_conversacion', methods=['POST'])
def guardar_conversacion():

    data = request.json

    usuario = data.get('usuario')
    mensaje = data.get('mensaje')
    fecha = data.get('fecha')

    print("Usuario:", usuario)
    print("Mensaje:", mensaje)
    print("Fecha:", fecha)

    return jsonify({
        "status": "ok",
        "message": "Conversación guardada"
    })

if __name__ == '__main__':
    app.run(debug=True)
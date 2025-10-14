from flask import Flask, jsonify, request
import time

#Creamos la aplicación Flask
app = Flask(__name__)

# Simulamos una base de datos de usuarios
users_db = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com"},
    3: {"id": 3, "name": "Charlie", "email": "charlie@example.com"}
}

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Endpoint síncrono para obtener información de un usuario"""
    print(f"🔵 Servidor: Recibida petición para usuario {user_id}")
    
    # Simulamos un procesamiento que toma tiempo
    time.sleep(2)  # 2 segundos de "procesamiento"
    
    # Buscamos el usuario en la "base de datos"
    user = users_db.get(user_id)
    if user:
        print(f"🟢 Servidor: Enviando respuesta para usuario {user_id}")
        return jsonify({"status": "success", "data": user})
    else:
        print(f"🔴 Servidor: Usuario {user_id} no encontrado")
        return jsonify({"status": "error", "message": "User not found"}), 404

@app.route('/api/users', methods=['POST'])
def create_user():
    """Endpoint síncrono para crear un usuario"""
    print("🔵 Servidor: Recibida petición para crear usuario")
    
    try:
        # Intentamos obtener el JSON del cuerpo de la petición
        data = request.get_json()
    except Exception:
        # Si el JSON está mal formado, devolvemos un error
        return jsonify({"status": "error", "message": "Malformed JSON"}), 400

    # Validamos los datos recibidos
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({"status": "error", "message": "Missing required fields"}), 400
    
    # Simulamos procesamiento
    time.sleep(1)
    
    # Creamos un nuevo usuario
    new_id = max(users_db.keys()) + 1 if users_db else 1
    new_user = {
        "id": new_id,
        "name": data['name'],
        "email": data['email']
    }
    # Guardamos el nuevo usuario en la "base de datos"
    users_db[new_id] = new_user
    
    print(f"🟢 Servidor: Usuario {new_id} creado exitosamente")
    return jsonify({"status": "success", "data": new_user}), 201

if __name__ == '__main__':
    print("🚀 Iniciando servidor síncrono en http://localhost:5000")
    # Set debug=False in production environments
    app.run(debug=False, host='0.0.0.0', port=5000)
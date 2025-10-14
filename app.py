import os
from flask import Flask, jsonify
from supabase import create_client

# Variables de entorno se mantienen en mayúsculas (constantes)
# Usamos 'os.environ.get' en minúsculas.
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

# Inicialización de la aplicación Flask (la clase 'Flask' lleva mayúscula inicial)
app = Flask(__name__)

# Inicialización del cliente Supabase
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Definición de ruta con minúsculas y snake_case para la función
@app.route('/usuarios', methods=['GET'])
def get_usuarios():
    try:
        # Llamadas a métodos en minúsculas: table, select, execute
        # Los nombres de las tablas suelen ir en minúsculas en bases de datos.
        response = supabase.table('usuarios').select('*').execute()

        # Las variables locales usan snake_case
        # 'getattr' y 'None' usan minúsculas.
        data = getattr(response, 'data', None)
        error = getattr(response, 'error', None)

        if error:
            # 'jsonify' y 'str' usan minúsculas
            return jsonify({"error": str(error)}), 500

        if data is None:
            return jsonify({"error": "No data received from Supabase"}), 500

        return jsonify(data), 200
    except Exception as e:
        # 'except' y 'Exception' usan las convenciones correctas
        return jsonify({"error": "Excepción: " + str(e)}), 500

if __name__ == '__main__':
    # La instancia de la aplicación es 'app' en minúsculas
    app.run(host='0.0.0.0', port=5000)

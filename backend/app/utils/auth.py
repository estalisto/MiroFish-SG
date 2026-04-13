import os
from functools import wraps
from flask import request, jsonify, current_app
from google.oauth2 import id_token
from google.auth.transport import requests
from dotenv import load_dotenv

load_dotenv()

# Variables
GOOGLE_CLIENT_ID = os.environ.get('OIDC_CLIENT_ID', 'tbd')
ALLOWED_EMAILS = os.environ.get('ALLOWED_EMAILS', '').split(',')

def verify_google_token(token):
    try:
        idinfo = id_token.verify_oauth2_token(token, requests.Request(), GOOGLE_CLIENT_ID)
        return idinfo
    except ValueError:
        # Invalid token
        return None

def login_required():
    def wrapper(fn):
        @wraps(fn)
        def decorated_view(*args, **kwargs):
            # Obtener el token del header Authorization: Bearer <token>
            auth_header = request.headers.get("Authorization")
            if not auth_header or not auth_header.startswith("Bearer "):
                return jsonify({"success": False, "error": "Acceso denegado: Token requerido"}), 401
            
            token = auth_header.split(" ")[1]
            
            # Verificar con google
            user_info = verify_google_token(token)
            if not user_info:
                return jsonify({"success": False, "error": "Acceso denegado: Token inválido o expirado"}), 401
            
            # Verificar email
            user_email = user_info.get("email")
            if user_email not in [email.strip() for email in ALLOWED_EMAILS if email.strip()]:
                return jsonify({"success": False, "error": "Acceso denegado: Usuario no autorizado"}), 403
            
            # Inyectar user context si se necesita en args
            request.user_email = user_email
            
            return fn(*args, **kwargs)
        return decorated_view
    return wrapper

def protect_all_routes(app):
    @app.before_request
    def require_login():
        # Excluir rutas de OPTIONS (CORS preflight) y utilidades públicas / estáticos
        if request.method == "OPTIONS" or request.path.startswith("/health"):
            return
            
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return jsonify({"success": False, "error": "Token requerido"}), 401
            
        token = auth_header.split(" ")[1]
        user_info = verify_google_token(token)
        
        if not user_info:
            return jsonify({"success": False, "error": "Token inválido"}), 401
            
        user_email = user_info.get("email")
        if user_email not in [email.strip() for email in ALLOWED_EMAILS if email.strip()]:
            return jsonify({"success": False, "error": f"Acceso denegado para {user_email}"}), 403
        
        request.user_email = user_email

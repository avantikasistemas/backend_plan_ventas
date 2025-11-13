"""
Middleware de autorización basado en perfiles.
Permite validar permisos según el rol del usuario (DIRECTOR vs COORDINADOR).
"""
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable
import jwt
from Config.jwt_config import SECRET_KEY, ALGORITHM


class AuthorizationMiddleware(BaseHTTPMiddleware):
    """
    Middleware que valida permisos basados en perfiles de usuario.
    """
    
    async def dispatch(self, request: Request, call_next: Callable):
        # Rutas públicas que no requieren autorización
        public_routes = ["/api/login", "/docs", "/redoc", "/openapi.json"]
        
        if request.url.path in public_routes or request.url.path.startswith("/docs") or request.url.path.startswith("/redoc"):
            return await call_next(request)
        
        # Aquí puedes agregar lógica adicional de autorización
        # Por ejemplo, validar que ciertos endpoints solo sean accesibles por directores
        
        response = await call_next(request)
        return response


def require_director(request: Request):
    """
    Decorator/función para validar que el usuario tenga perfil de Director.
    Se puede usar en endpoints que requieran permisos de admin.
    
    Usage:
        @router.get("/admin-only")
        def admin_endpoint(request: Request):
            require_director(request)
            # ... resto del código
    """
    try:
        # Obtener token del header
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Token no proporcionado")
        
        token = auth_header.split(" ")[1]
        
        # Decodificar token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        # Validar que sea director
        if payload.get("codigo_perfil") != "DIRECTOR":
            raise HTTPException(
                status_code=403, 
                detail="Acceso denegado. Se requieren permisos de Director de Ventas"
            )
        
        return payload
        
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expirado")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token inválido")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error de autorización: {str(e)}")


def require_coordinador(request: Request):
    """
    Decorator/función para validar que el usuario tenga perfil de Coordinador o Director.
    Los directores también pueden acceder a funciones de coordinador.
    
    Usage:
        @router.get("/coordinador-endpoint")
        def coord_endpoint(request: Request):
            require_coordinador(request)
            # ... resto del código
    """
    try:
        # Obtener token del header
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Token no proporcionado")
        
        token = auth_header.split(" ")[1]
        
        # Decodificar token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        # Validar que sea coordinador o director
        codigo_perfil = payload.get("codigo_perfil")
        if codigo_perfil not in ["COORDINADOR", "DIRECTOR"]:
            raise HTTPException(
                status_code=403, 
                detail="Acceso denegado. Se requieren permisos de Coordinador"
            )
        
        return payload
        
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expirado")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token inválido")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error de autorización: {str(e)}")


def get_user_from_token(request: Request):
    """
    Extrae la información del usuario desde el token JWT.
    
    Returns:
        dict: Información del usuario del token
    """
    try:
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return None
        
        token = auth_header.split(" ")[1]
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        return {
            "id": payload.get("id"),
            "email": payload.get("email"),
            "nombre": payload.get("nombre"),
            "codigo_perfil": payload.get("codigo_perfil"),
            "is_admin": payload.get("is_admin", False)
        }
        
    except Exception as e:
        print(f"Error extrayendo usuario del token: {str(e)}")
        return None


def filtrar_por_responsable(request: Request, items: list, campo_responsable: str = "responsable"):
    """
    Filtra una lista de items según el perfil del usuario.
    Los directores ven todo, los coordinadores solo ven lo suyo (basado en su nombre).
    
    Args:
        request (Request): Request de FastAPI con el token
        items (list): Lista de items a filtrar
        campo_responsable (str): Nombre del campo que contiene el responsable
        
    Returns:
        list: Items filtrados según el perfil
    """
    user_info = get_user_from_token(request)
    
    if not user_info:
        return []
    
    # Si es director, retorna todo
    if user_info["is_admin"]:
        return items
    
    # Si es coordinador, filtra por su nombre como responsable
    nombre_usuario = user_info["nombre"]
    if not nombre_usuario:
        return []
    
    # Filtrar items donde el campo de responsable coincida con el nombre del usuario
    return [
        item for item in items 
        if isinstance(item, dict) and item.get(campo_responsable) == nombre_usuario
    ]

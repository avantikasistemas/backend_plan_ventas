from fastapi import APIRouter, Request, Depends
from sqlalchemy.orm import Session
from Class.Ventas import Ventas
from Utils.decorator import http_decorator
from Config.db import get_db

ventas_router = APIRouter()

# ==================== AÑOS ====================

@ventas_router.post('/ventas/anios/listar', tags=["Ventas"], response_model=dict)
@http_decorator
def obtener_anios(request: Request, db: Session = Depends(get_db)):
    """Obtiene todos los años activos del plan de ventas."""
    response = Ventas(db).obtener_anios()
    return response


@ventas_router.post('/ventas/anios', tags=["Ventas"], response_model=dict)
@http_decorator
def crear_anio(request: Request, db: Session = Depends(get_db)):
    """Crea un nuevo año para el plan de ventas. Solo directores."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).crear_anio(data)
    return response


# ==================== OBJETIVOS ====================

@ventas_router.post('/ventas/objetivos/listar', tags=["Ventas"], response_model=dict)
@http_decorator
def obtener_objetivos(request: Request, db: Session = Depends(get_db)):
    """Obtiene los objetivos de un año específico."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).obtener_objetivos_por_anio(data)
    return response


@ventas_router.post('/ventas/objetivos', tags=["Ventas"], response_model=dict)
@http_decorator
def guardar_objetivos(request: Request, db: Session = Depends(get_db)):
    """Guarda los objetivos de un año (reemplaza existentes). Solo directores."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).guardar_objetivos(data)
    return response


@ventas_router.post('/ventas/objetivos/crear', tags=["Ventas"], response_model=dict)
@http_decorator
def crear_objetivo(request: Request, db: Session = Depends(get_db)):
    """Crea un nuevo objetivo para un año. Solo directores."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).crear_objetivo(data)
    return response


@ventas_router.post('/ventas/objetivos/actualizar', tags=["Ventas"], response_model=dict)
@http_decorator
def actualizar_objetivo(request: Request, db: Session = Depends(get_db)):
    """Actualiza un objetivo existente. Solo directores."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).actualizar_objetivo(data)
    return response


@ventas_router.post('/ventas/objetivos/eliminar', tags=["Ventas"], response_model=dict)
@http_decorator
def eliminar_objetivo(request: Request, db: Session = Depends(get_db)):
    """Elimina (marca como inactivo) un objetivo. Solo directores."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).eliminar_objetivo(data)
    return response


# ==================== ACCIONES SMART ====================

@ventas_router.post('/ventas/acciones/listar', tags=["Ventas"], response_model=dict)
@http_decorator
def obtener_acciones(request: Request, db: Session = Depends(get_db)):
    """Obtiene las acciones SMART de un año específico."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).obtener_acciones_por_anio(data)
    return response


@ventas_router.post('/ventas/acciones/crear', tags=["Ventas"], response_model=dict)
@http_decorator
def crear_accion(request: Request, db: Session = Depends(get_db)):
    """Crea una nueva acción SMART. Solo directores."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).crear_accion(data)
    return response


@ventas_router.post('/ventas/acciones/actualizar', tags=["Ventas"], response_model=dict)
@http_decorator
def actualizar_accion(request: Request, db: Session = Depends(get_db)):
    """Actualiza una acción SMART existente. Solo directores."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).actualizar_accion(data)
    return response


@ventas_router.post('/ventas/acciones/eliminar', tags=["Ventas"], response_model=dict)
@http_decorator
def eliminar_accion(request: Request, db: Session = Depends(get_db)):
    """Elimina (marca como inactivo) una acción. Solo directores."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).eliminar_accion(data)
    return response


# ==================== SEGUIMIENTO ====================

@ventas_router.post('/ventas/seguimiento/obtener', tags=["Ventas"], response_model=dict)
@http_decorator
def obtener_seguimiento(request: Request, db: Session = Depends(get_db)):
    """Obtiene el seguimiento mensual de una acción."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).obtener_seguimiento_por_accion(data)
    return response


@ventas_router.post('/ventas/seguimiento/guardar', tags=["Ventas"], response_model=dict)
@http_decorator
def guardar_seguimiento(request: Request, db: Session = Depends(get_db)):
    """Guarda el avance de un mes específico."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).guardar_seguimiento(data)
    return response


# ==================== COORDINADORES Y ZONAS ====================

@ventas_router.post('/ventas/coordinadores/listar', tags=["Ventas"], response_model=dict)
@http_decorator
def obtener_coordinadores(request: Request, db: Session = Depends(get_db)):
    """Obtiene la lista de coordinadores con sus zonas asignadas."""
    data = getattr(request.state, "json_data", {})
    response = Ventas(db).obtener_coordinadores_zonas(data)
    return response


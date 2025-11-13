from Utils.tools import Tools, CustomException
from Utils.image_utils import ImageUtils
from sqlalchemy import text, func, select, and_
from sqlalchemy.exc import IntegrityError
from datetime import date, datetime
from collections import defaultdict
from typing import List, Dict, Any
from Models.IntranetUsuariosVentasModel import IntranetUsuariosVentasModel
from Models.IntranetPerfilesVentasModel import IntranetPerfilesVentasModel
from Models.IntranetAniosVentasModel import IntranetAniosVentasModel
from Models.IntranetObjetivosVentasModel import IntranetObjetivosVentasModel
from Models.IntranetAccionesVentasModel import IntranetAccionesVentasModel
from Models.IntranetSeguimientoVentasModel import IntranetSeguimientoVentasModel

class Querys:

    def __init__(self, db):
        self.db = db
        self.tools = Tools()
        self.query_params = dict()

    # Función para validar login de usuario con SQLAlchemy ORM
    def validar_login(self, email: str, clave: str):
        """
        Valida las credenciales del usuario en la base de datos usando SQLAlchemy ORM.
        
        Args:
            email (str): Email del usuario
            clave (str): Contraseña (ya en mayúsculas)
            
        Returns:
            dict: Datos del usuario incluyendo perfil si es válido
            
        Raises:
            CustomException: Si las credenciales son incorrectas o el usuario está inactivo
        """
        try:
            # Consultar usuario con perfil usando SQLAlchemy ORM con join
            user = (
                self.db.query(IntranetUsuariosVentasModel, IntranetPerfilesVentasModel)
                .join(IntranetPerfilesVentasModel, IntranetUsuariosVentasModel.id_perfil == IntranetPerfilesVentasModel.id)
                .filter(IntranetUsuariosVentasModel.email == email)
                .filter(IntranetUsuariosVentasModel.estado == 1)
                .first()
            )
            
            # Validar si existe el usuario
            if not user:
                raise CustomException("Email o contraseña incorrectos")
            
            usuario_obj, perfil_obj = user
            
            # Validar contraseña
            if usuario_obj.clave != clave:
                raise CustomException("Email o contraseña incorrectos")
            
            # Validar si el perfil está activo
            if perfil_obj.estado != 1:
                raise CustomException("Perfil inactivo. Contacte al administrador")
            
            # Actualizar último acceso
            usuario_obj.ultimo_acceso = datetime.now()
            self.db.commit()
            
            # Retornar datos del usuario con perfil
            return {
                "id": usuario_obj.id,
                "email": usuario_obj.email,
                "nombre": usuario_obj.nombre,
                "perfil": {
                    "id": perfil_obj.id,
                    "nombre_perfil": perfil_obj.nombre_perfil,
                    "codigo_perfil": perfil_obj.codigo_perfil,
                    "descripcion": perfil_obj.descripcion
                },
                "is_admin": perfil_obj.codigo_perfil
            }
            
        except CustomException as e:
            raise e
        except Exception as ex:
            print(f"Error en validar_login: {str(ex)}")
            raise CustomException("Error al validar credenciales")
    
    # Función para validar si el usuario tiene permisos de director
    def es_director(self, email: str):
        """
        Verifica si un usuario tiene perfil de Director.
        
        Args:
            email (str): Email del usuario
            
        Returns:
            bool: True si es director, False si no
        """
        try:
            user = (
                self.db.query(IntranetUsuariosVentasModel, IntranetPerfilesVentasModel)
                .join(IntranetPerfilesVentasModel, IntranetUsuariosVentasModel.id_perfil == IntranetPerfilesVentasModel.id)
                .filter(IntranetUsuariosVentasModel.email == email)
                .filter(IntranetUsuariosVentasModel.estado == 1)
                .first()
            )
            
            if not user:
                return False
            
            usuario_obj, perfil_obj = user
            return perfil_obj.codigo_perfil == 'DIRECTOR'
            
        except Exception as ex:
            print(f"Error en es_director: {str(ex)}")
            return False
    
    # Función para obtener información del usuario por email
    def obtener_usuario_por_email(self, email: str):
        """
        Obtiene la información completa de un usuario por su email.
        
        Args:
            email (str): Email del usuario
            
        Returns:
            dict: Información del usuario o None si no existe
        """
        try:
            user = (
                self.db.query(IntranetUsuariosVentasModel, IntranetPerfilesVentasModel)
                .join(IntranetPerfilesVentasModel, IntranetUsuariosVentasModel.id_perfil == IntranetPerfilesVentasModel.id)
                .filter(IntranetUsuariosVentasModel.email == email)
                .filter(IntranetUsuariosVentasModel.estado == 1)
                .first()
            )
            
            if not user:
                return None
            
            usuario_obj, perfil_obj = user
            
            return {
                "id": usuario_obj.id,
                "email": usuario_obj.email,
                "nombre": usuario_obj.nombre,
                "perfil": {
                    "id": perfil_obj.id,
                    "nombre_perfil": perfil_obj.nombre_perfil,
                    "codigo_perfil": perfil_obj.codigo_perfil
                },
                "is_admin": perfil_obj.codigo_perfil == 'DIRECTOR'
            }
            
        except Exception as ex:
            print(f"Error en obtener_usuario_por_email: {str(ex)}")
            return None

    # ==================== AÑOS ====================

    def obtener_anios_activos(self):
        """
        Obtiene todos los años activos ordenados descendentemente.
        
        Returns:
            list: Lista de diccionarios con información de los años
        """
        try:
            stmt = select(IntranetAniosVentasModel).where(
                IntranetAniosVentasModel.estado == 1
            ).order_by(IntranetAniosVentasModel.anio.desc())
            
            result = self.db.execute(stmt).scalars().all()
            return [anio.to_dict() for anio in result]
        except Exception as e:
            print(f"Error al obtener años activos: {e}")
            return []

    def obtener_anio_por_id(self, id_anio: int):
        """
        Obtiene un año específico por su ID.
        
        Args:
            id_anio (int): ID del año
            
        Returns:
            dict: Información del año o None
        """
        try:
            stmt = select(IntranetAniosVentasModel).where(
                IntranetAniosVentasModel.id == id_anio
            )
            result = self.db.execute(stmt).scalar_one_or_none()
            return result.to_dict() if result else None
        except Exception as e:
            print(f"Error al obtener año por ID {id_anio}: {e}")
            return None

    def obtener_anio_por_numero(self, anio: int):
        """
        Obtiene un año específico por su número.
        
        Args:
            anio (int): Número del año (ej: 2025)
            
        Returns:
            dict: Información del año o None
        """
        try:
            stmt = select(IntranetAniosVentasModel).where(
                IntranetAniosVentasModel.anio == anio
            )
            result = self.db.execute(stmt).scalar_one_or_none()
            return result.to_dict() if result else None
        except Exception as e:
            print(f"Error al obtener año {anio}: {e}")
            return None

    def crear_anio(self, anio: int):
        """
        Crea un nuevo año en el plan de ventas.
        
        Args:
            anio (int): Número del año a crear
            
        Returns:
            dict: Información del año creado o None si ya existe
            
        Raises:
            Exception: Si el año ya existe
        """
        try:
            # Verificar si el año ya existe
            existe = self.obtener_anio_por_numero(anio)
            if existe:
                raise Exception(f"El año {anio} ya existe en el sistema")
            
            # Crear nuevo año
            nuevo_anio = IntranetAniosVentasModel(
                anio=anio,
                estado=1
            )
            
            self.db.add(nuevo_anio)
            self.db.commit()
            self.db.refresh(nuevo_anio)
            
            return nuevo_anio.to_dict()
            
        except IntegrityError:
            self.db.rollback()
            raise Exception(f"El año {anio} ya existe en el sistema")
        except Exception as e:
            self.db.rollback()
            print(f"Error al crear año {anio}: {e}")
            raise e
        except Exception as e:
            self.db.rollback()
            print(f"Error al crear año {anio}: {e}")
            raise e

    # ==================== OBJETIVOS ====================

    def obtener_objetivos_por_anio(self, id_anio: int):
        """
        Obtiene todos los objetivos activos de un año.
        
        Args:
            id_anio (int): ID del año
            
        Returns:
            list: Lista de diccionarios con los objetivos
        """
        try:
            stmt = select(IntranetObjetivosVentasModel).where(
                and_(
                    IntranetObjetivosVentasModel.id_anio == id_anio,
                    IntranetObjetivosVentasModel.estado == 1
                )
            ).order_by(IntranetObjetivosVentasModel.id.asc())
            
            result = self.db.execute(stmt).scalars().all()
            return [obj.to_dict() for obj in result]
            
        except Exception as e:
            print(f"Error al obtener objetivos del año {id_anio}: {e}")
            return []

    def crear_objetivo(self, id_anio: int, descripcion: str):
        """
        Crea un nuevo objetivo para un año.
        
        Args:
            id_anio (int): ID del año
            descripcion (str): Descripción del objetivo
            
        Returns:
            dict: Información del objetivo creado
        """
        try:
            nuevo_objetivo = IntranetObjetivosVentasModel(
                id_anio=id_anio,
                descripcion=descripcion
            )
            
            self.db.add(nuevo_objetivo)
            self.db.commit()
            self.db.refresh(nuevo_objetivo)
            
            return nuevo_objetivo.to_dict()
            
        except Exception as e:
            self.db.rollback()
            print(f"Error al crear objetivo: {e}")
            raise e

    def actualizar_objetivo(self, id_objetivo: int, descripcion: str):
        """
        Actualiza un objetivo existente.
        
        Args:
            id_objetivo (int): ID del objetivo
            descripcion (str): Nueva descripción
            
        Returns:
            dict: Información del objetivo actualizado
        """
        try:
            stmt = select(IntranetObjetivosVentasModel).where(
                IntranetObjetivosVentasModel.id == id_objetivo
            )
            objetivo = self.db.execute(stmt).scalar_one_or_none()
            
            if not objetivo:
                raise Exception(f"No se encontró el objetivo con ID {id_objetivo}")
            
            objetivo.descripcion = descripcion
            objetivo.fecha_modificacion = func.getdate()
            
            self.db.commit()
            self.db.refresh(objetivo)
            
            return objetivo.to_dict()
            
        except Exception as e:
            self.db.rollback()
            print(f"Error al actualizar objetivo {id_objetivo}: {e}")
            raise e

    def eliminar_objetivo(self, id_objetivo: int):
        """
        Elimina (marca como inactivo) un objetivo.
        
        Args:
            id_objetivo (int): ID del objetivo
            
        Returns:
            bool: True si se eliminó correctamente
        """
        try:
            stmt = select(IntranetObjetivosVentasModel).where(
                IntranetObjetivosVentasModel.id == id_objetivo
            )
            objetivo = self.db.execute(stmt).scalar_one_or_none()
            
            if not objetivo:
                raise Exception(f"No se encontró el objetivo con ID {id_objetivo}")
            
            objetivo.estado = 0
            objetivo.fecha_modificacion = func.getdate()
            
            self.db.commit()
            return True
            
        except Exception as e:
            self.db.rollback()
            print(f"Error al eliminar objetivo {id_objetivo}: {e}")
            raise e

    def guardar_objetivos_bulk(self, id_anio: int, objetivos: list):
        """
        Guarda múltiples objetivos para un año (reemplaza los existentes).
        
        Args:
            id_anio (int): ID del año
            objetivos (list): Lista de strings con los objetivos
            
        Returns:
            list: Lista de objetivos creados
        """
        try:
            # Marcar como inactivos los objetivos actuales
            stmt = select(IntranetObjetivosVentasModel).where(
                IntranetObjetivosVentasModel.id_anio == id_anio
            )
            objetivos_actuales = self.db.execute(stmt).scalars().all()
            
            for obj in objetivos_actuales:
                obj.estado = 0
            
            # Crear nuevos objetivos
            nuevos_objetivos = []
            for descripcion in objetivos:
                if descripcion and descripcion.strip():
                    nuevo_obj = IntranetObjetivosVentasModel(
                        id_anio=id_anio,
                        descripcion=descripcion.strip(),
                        estado=1
                    )
                    self.db.add(nuevo_obj)
                    nuevos_objetivos.append(nuevo_obj)
            
            self.db.commit()
            
            # Refrescar todos los nuevos objetivos
            for obj in nuevos_objetivos:
                self.db.refresh(obj)
            
            return [obj.to_dict() for obj in nuevos_objetivos]
            
        except Exception as e:
            self.db.rollback()
            print(f"Error al guardar objetivos en bulk: {e}")
            raise e

    # ==================== ACCIONES SMART ====================

    def obtener_acciones_por_anio(self, id_anio: int):
        """
        Obtiene todas las acciones SMART activas de un año.
        
        Args:
            id_anio (int): ID del año
            
        Returns:
            list: Lista de diccionarios con las acciones
        """
        try:
            stmt = select(IntranetAccionesVentasModel).where(
                and_(
                    IntranetAccionesVentasModel.id_anio == id_anio,
                    IntranetAccionesVentasModel.estado == 1
                )
            ).order_by(IntranetAccionesVentasModel.id.asc())
            
            result = self.db.execute(stmt).scalars().all()
            return [accion.to_dict() for accion in result]
            
        except Exception as e:
            print(f"Error al obtener acciones del año {id_anio}: {e}")
            return []

    def obtener_accion_por_id(self, id_accion: int):
        """
        Obtiene una acción específica por su ID.
        
        Args:
            id_accion (int): ID de la acción
            
        Returns:
            dict: Información de la acción o None
        """
        try:
            stmt = select(IntranetAccionesVentasModel).where(
                IntranetAccionesVentasModel.id == id_accion
            )
            result = self.db.execute(stmt).scalar_one_or_none()
            return result.to_dict() if result else None
        except Exception as e:
            print(f"Error al obtener acción por ID {id_accion}: {e}")
            return None

    def crear_accion(self, id_anio: int, accion: str, responsable: int = None, 
                     zona: str = None, indicador: str = None, frecuencia: str = None, 
                     coordinacion: str = None, meta_anual: float = 0):
        """
        Crea una nueva acción SMART.
        
        Args:
            id_anio (int): ID del año
            accion (str): Descripción de la acción
            responsable (int): ID del usuario coordinador (intranet_usuarios_ventas)
            zona (str): Zona asignada
            indicador (str): Indicador de medición
            frecuencia (str): Frecuencia de medición
            coordinacion (str): Coordinación del coordinador
            meta_anual (float): Meta anual numérica
            
        Returns:
            dict: Información de la acción creada
        """
        try:
            nueva_accion = IntranetAccionesVentasModel(
                id_anio=id_anio,
                accion=accion,
                responsable=responsable,
                zona=zona,
                indicador=indicador,
                frecuencia=frecuencia,
                coordinacion=coordinacion,
                meta_anual=meta_anual
            )
            
            self.db.add(nueva_accion)
            self.db.commit()
            self.db.refresh(nueva_accion)
            
            return nueva_accion.to_dict()
            
        except Exception as e:
            self.db.rollback()
            print(f"Error al crear acción: {e}")
            raise e

    def actualizar_accion(self, id_accion: int, data: dict):
        """
        Actualiza una acción existente.
        
        Args:
            id_accion (int): ID de la acción
            data (dict): Datos a actualizar
            
        Returns:
            dict: Información de la acción actualizada
        """
        try:
            stmt = select(IntranetAccionesVentasModel).where(
                IntranetAccionesVentasModel.id == id_accion
            )
            accion = self.db.execute(stmt).scalar_one_or_none()
            
            if not accion:
                raise Exception(f"Acción con ID {id_accion} no encontrada")
            
            # Actualizar campos
            if 'accion' in data:
                accion.accion = data['accion']
            if 'responsable' in data:
                accion.responsable = data['responsable']
            if 'zona' in data:
                accion.zona = data['zona']
            if 'indicador' in data:
                accion.indicador = data['indicador']
            if 'frecuencia' in data:
                accion.frecuencia = data['frecuencia']
            if 'coordinacion' in data:
                accion.coordinacion = data['coordinacion']
            if 'metaAnual' in data:
                accion.meta_anual = data['metaAnual']
            
            self.db.commit()
            self.db.refresh(accion)
            
            return accion.to_dict()
            
        except Exception as e:
            self.db.rollback()
            print(f"Error al actualizar acción {id_accion}: {e}")
            raise e

    def eliminar_accion(self, id_accion: int):
        """
        Elimina (marca como inactivo) una acción.
        
        Args:
            id_accion (int): ID de la acción
            
        Returns:
            bool: True si se eliminó correctamente
        """
        try:
            stmt = select(IntranetAccionesVentasModel).where(
                IntranetAccionesVentasModel.id == id_accion
            )
            accion = self.db.execute(stmt).scalar_one_or_none()
            
            if not accion:
                raise Exception(f"Acción con ID {id_accion} no encontrada")
            
            accion.estado = 0
            self.db.commit()
            
            return True
            
        except Exception as e:
            self.db.rollback()
            print(f"Error al eliminar acción {id_accion}: {e}")
            raise e

    # ==================== SEGUIMIENTO ====================

    def obtener_seguimiento_por_accion(self, id_accion: int):
        """
        Obtiene todo el seguimiento mensual de una acción.
        
        Args:
            id_accion (int): ID de la acción
            
        Returns:
            dict: Diccionario con estructura {mes: {valor: X}, ...}
        """
        try:
            stmt = select(IntranetSeguimientoVentasModel).where(
                and_(
                    IntranetSeguimientoVentasModel.id_accion == id_accion,
                    IntranetSeguimientoVentasModel.estado == 1
                )
            ).order_by(IntranetSeguimientoVentasModel.mes.asc())
            
            result = self.db.execute(stmt).scalars().all()
            
            # Convertir a formato {mes: {valor: X}}
            seguimiento = {}
            for seg in result:
                seguimiento[seg.mes] = {
                    "valor": float(seg.valor) if seg.valor else 0,
                    "comentario": seg.comentario
                }
            
            return seguimiento
            
        except Exception as e:
            print(f"Error al obtener seguimiento de acción {id_accion}: {e}")
            return {}

    def upsert_seguimiento(self, id_accion: int, mes: int, valor: float, comentario: str = None):
        """
        Crea o actualiza el seguimiento de un mes específico.
        
        Args:
            id_accion (int): ID de la acción
            mes (int): Mes (1-12)
            valor (float): Valor del mes
            comentario (str, optional): Comentarios/notas del mes
            
        Returns:
            dict: Información del seguimiento
        """
        try:
            # Buscar si existe
            stmt = select(IntranetSeguimientoVentasModel).where(
                and_(
                    IntranetSeguimientoVentasModel.id_accion == id_accion,
                    IntranetSeguimientoVentasModel.mes == mes
                )
            )
            seguimiento = self.db.execute(stmt).scalar_one_or_none()
            
            if seguimiento:
                # Actualizar existente
                seguimiento.valor = valor
                if comentario is not None:
                    seguimiento.comentario = comentario
                seguimiento.estado = 1
            else:
                # Crear nuevo
                seguimiento = IntranetSeguimientoVentasModel(
                    id_accion=id_accion,
                    mes=mes,
                    valor=valor,
                    comentario=comentario
                )
                self.db.add(seguimiento)
            
            self.db.commit()
            self.db.refresh(seguimiento)
            
            return seguimiento.to_dict()
            
        except Exception as e:
            self.db.rollback()
            print(f"Error al upsert seguimiento acción {id_accion}, mes {mes}: {e}")
            raise e

    # ==================== COORDINADORES Y ZONAS ====================
    
    def obtener_coordinadores_con_zonas(self) -> List[Dict[str, Any]]:
        """
        Consulta coordinadores desde intranet_usuarios_ventas (id_perfil=2, estado=1)
        y los relaciona con terceros_ventas para obtener sus zonas.
        
        Returns:
            Lista de diccionarios con coordinadores y sus zonas asignadas:
            [
                {
                    'id': 123,  # ID del usuario en intranet_usuarios_ventas
                    'nombre': 'Nombre del coordinador',
                    'email': 'correo@ejemplo.com',
                    'coordinacion': 'Tipo de coordinación',
                    'zonas': ['Zona 1', 'Zona 2', ...]
                },
                ...
            ]
        """
        try:
            # Query para obtener coordinadores y sus zonas
            query = text("""
                SELECT 
                    u.id,
                    u.nombre,
                    u.email,
                    t.coodinacion as coordinacion,
                    t.descripcion as zona
                FROM intranet_usuarios_ventas u
                LEFT JOIN terceros_ventas t ON t.usuario_venta_id = u.id AND t.activo = 'S'
                WHERE u.id_perfil = 2 
                  AND u.estado = 1
                ORDER BY u.nombre ASC
            """)
            
            result = self.db.execute(query)
            rows = result.fetchall()
            
            # Diccionario para agrupar por coordinador
            coordinadores_dict = defaultdict(lambda: {
                'id': 0,
                'nombre': '',
                'email': '',
                'coordinacion': '',
                'zonas': []
            })
            
            # Procesar cada fila
            for row in rows:
                # Usar el id del usuario como clave única
                key = row.id
                
                # Si es la primera vez que vemos este coordinador, llenar sus datos
                if not coordinadores_dict[key]['nombre']:
                    coordinadores_dict[key]['id'] = row.id
                    coordinadores_dict[key]['nombre'] = row.nombre
                    coordinadores_dict[key]['email'] = row.email
                    coordinadores_dict[key]['coordinacion'] = row.coordinacion or ''
                
                # Agregar la zona a la lista si existe y no está duplicada
                if row.zona and row.zona not in coordinadores_dict[key]['zonas']:
                    coordinadores_dict[key]['zonas'].append(row.zona)
            
            # Convertir el diccionario a lista
            resultado = list(coordinadores_dict.values())
            
            return resultado
            
        except Exception as e:
            print(f"Error al obtener coordinadores con zonas: {e}")
            return []

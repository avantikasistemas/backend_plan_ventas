from Utils.tools import Tools, CustomException
from Utils.querys import Querys

class Ventas:
    """
    Clase para gestionar la lógica de negocio de años y objetivos del plan de ventas.
    """

    def __init__(self, db):
        self.db = db
        self.tools = Tools()
        self.querys = Querys(self.db)

    # ==================== AÑOS ====================

    def obtener_anios(self):
        """Obtiene todos los años activos del plan de ventas."""
        try:
            anios = self.querys.obtener_anios_activos()
            return self.tools.output(200, "Años obtenidos exitosamente", anios)
        except Exception as e:
            print(f"Error al obtener años: {e}")
            raise CustomException(f"Error al obtener años: {str(e)}")

    def crear_anio(self, data: dict):
        """
        Crea un nuevo año para el plan de ventas.
        
        Args:
            data (dict): {"anio": 2026}
        """
        try:
            anio = data.get("anio")

            if not anio:
                raise CustomException("El campo 'anio' es requerido")

            # Verificar que el año no exista
            existe = self.querys.obtener_anio_por_numero(anio)
            if existe:
                raise CustomException(f"El año {anio} ya existe en el sistema")

            # Crear año
            nuevo_anio = self.querys.crear_anio(anio)
            
            return self.tools.output(200, f"Año {anio} creado exitosamente", nuevo_anio)
            
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al crear año: {e}")
            raise CustomException(f"Error al crear año: {str(e)}")

    # ==================== OBJETIVOS ====================

    def obtener_objetivos_por_anio(self, data: dict):
        """
        Obtiene todos los objetivos de un año específico.
        
        Args:
            data (dict): {"id_anio": 1}
        """
        try:
            id_anio = data.get("id_anio")
            
            if not id_anio:
                raise CustomException("El campo 'id_anio' es requerido")
                
            objetivos = self.querys.obtener_objetivos_por_anio(id_anio)
            return self.tools.output(200, "Objetivos obtenidos exitosamente", objetivos)
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al obtener objetivos: {e}")
            raise CustomException(f"Error al obtener objetivos: {str(e)}")

    def guardar_objetivos(self, data: dict):
        """
        Guarda los objetivos de un año (reemplaza los existentes).
        
        Args:
            data (dict): {
                "id_anio": 1,
                "objetivos": ["Objetivo 1", "Objetivo 2", "Objetivo 3"]
            }
        """
        try:
            id_anio = data.get("id_anio")
            objetivos = data.get("objetivos", [])

            if not id_anio:
                raise CustomException("El campo 'id_anio' es requerido")

            if not objetivos or len(objetivos) == 0:
                raise CustomException("Debe proporcionar al menos un objetivo")

            # Guardar objetivos
            objetivos_guardados = self.querys.guardar_objetivos_bulk(id_anio, objetivos)
            
            return self.tools.output(
                200, 
                f"{len(objetivos_guardados)} objetivo(s) guardado(s) exitosamente", 
                objetivos_guardados
            )
            
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al guardar objetivos: {e}")
            raise CustomException(f"Error al guardar objetivos: {str(e)}")

    def crear_objetivo(self, data: dict):
        """
        Crea un nuevo objetivo para un año.
        
        Args:
            data (dict): {
                "id_anio": 1,
                "descripcion": "Aumentar ventas en 25%"
            }
        """
        try:
            id_anio = data.get("id_anio")
            descripcion = data.get("descripcion")

            if not id_anio:
                raise CustomException("El campo 'id_anio' es requerido")
            
            if not descripcion or not descripcion.strip():
                raise CustomException("El campo 'descripcion' es requerido")

            # Crear objetivo
            nuevo_objetivo = self.querys.crear_objetivo(id_anio, descripcion.strip())
            
            return self.tools.output(200, "Objetivo creado exitosamente", nuevo_objetivo)
            
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al crear objetivo: {e}")
            raise CustomException(f"Error al crear objetivo: {str(e)}")

    def actualizar_objetivo(self, data: dict):
        """
        Actualiza un objetivo existente.
        
        Args:
            data (dict): {
                "id_objetivo": 1,
                "descripcion": "Nueva descripción"
            }
        """
        try:
            id_objetivo = data.get("id_objetivo")
            descripcion = data.get("descripcion")

            if not id_objetivo:
                raise CustomException("El campo 'id_objetivo' es requerido")

            if not descripcion or not descripcion.strip():
                raise CustomException("El campo 'descripcion' es requerido")

            # Actualizar objetivo
            objetivo_actualizado = self.querys.actualizar_objetivo(id_objetivo, descripcion.strip())
            
            return self.tools.output(200, "Objetivo actualizado exitosamente", objetivo_actualizado)
            
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al actualizar objetivo: {e}")
            raise CustomException(f"Error al actualizar objetivo: {str(e)}")

    def eliminar_objetivo(self, data: dict):
        """
        Elimina (marca como inactivo) un objetivo.
        
        Args:
            data (dict): {"id_objetivo": 1}
        """
        try:
            id_objetivo = data.get("id_objetivo")
            
            if not id_objetivo:
                raise CustomException("El campo 'id_objetivo' es requerido")
            
            self.querys.eliminar_objetivo(id_objetivo)
            return self.tools.output(200, "Objetivo eliminado exitosamente", {"id": id_objetivo})
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al eliminar objetivo: {e}")
            raise CustomException(f"Error al eliminar objetivo: {str(e)}")

    # ==================== ACCIONES SMART ====================

    def obtener_acciones_por_anio(self, data: dict):
        """
        Obtiene todas las acciones SMART de un año específico.
        
        Args:
            data (dict): {"id_anio": 1}
        """
        try:
            id_anio = data.get("id_anio")
            
            if not id_anio:
                raise CustomException("El campo 'id_anio' es requerido")
                
            acciones = self.querys.obtener_acciones_por_anio(id_anio)
            return self.tools.output(200, "Acciones obtenidas exitosamente", acciones)
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al obtener acciones: {e}")
            raise CustomException(f"Error al obtener acciones: {str(e)}")

    def crear_accion(self, data: dict):
        """
        Crea una nueva acción SMART.
        
        Args:
            data (dict): {
                "id_anio": 1,
                "accion": "Incrementar ventas 35% en sector industria",
                "responsable": 5,  # ID del coordinador
                "zona": "Zona Norte",
                "indicador": "% Incremento facturación",
                "frecuencia": "Mensual",
                "coordinacion": "Coordinación Comercial",
                "metaAnual": 35
            }
        """
        try:
            id_anio = data.get("id_anio")
            accion = data.get("accion")
            
            if not id_anio:
                raise CustomException("El campo 'id_anio' es requerido")
            
            if not accion or not accion.strip():
                raise CustomException("El campo 'accion' es requerido")
            
            # Crear acción
            nueva_accion = self.querys.crear_accion(
                id_anio=id_anio,
                accion=accion.strip(),
                responsable=data.get("responsable"),
                zona=data.get("zona"),
                indicador=data.get("indicador"),
                frecuencia=data.get("frecuencia", "Mensual"),
                coordinacion=data.get("coordinacion"),
                meta_anual=data.get("metaAnual", 0)
            )
            
            return self.tools.output(200, "Acción creada exitosamente", nueva_accion)
            
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al crear acción: {e}")
            raise CustomException(f"Error al crear acción: {str(e)}")

    def actualizar_accion(self, data: dict):
        """
        Actualiza una acción existente.
        
        Args:
            data (dict): {
                "id": 1,
                "accion": "Nueva descripción",
                "responsable": "...",
                "indicador": "...",
                "frecuencia": "...",
                "sector": "...",
                "metaAnual": 50
            }
        """
        try:
            id_accion = data.get("id")
            
            if not id_accion:
                raise CustomException("El campo 'id' es requerido")
            
            # Actualizar acción
            accion_actualizada = self.querys.actualizar_accion(id_accion, data)
            
            return self.tools.output(200, "Acción actualizada exitosamente", accion_actualizada)
            
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al actualizar acción: {e}")
            raise CustomException(f"Error al actualizar acción: {str(e)}")

    def eliminar_accion(self, data: dict):
        """
        Elimina (marca como inactivo) una acción.
        
        Args:
            data (dict): {"id": 1}
        """
        try:
            id_accion = data.get("id")
            
            if not id_accion:
                raise CustomException("El campo 'id' es requerido")
            
            self.querys.eliminar_accion(id_accion)
            return self.tools.output(200, "Acción eliminada exitosamente", {"id": id_accion})
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al eliminar acción: {e}")
            raise CustomException(f"Error al eliminar acción: {str(e)}")

    # ==================== SEGUIMIENTO ====================

    def obtener_seguimiento_por_accion(self, data: dict):
        """
        Obtiene el seguimiento mensual de una acción.
        
        Args:
            data (dict): {"id_accion": 1}
        """
        try:
            id_accion = data.get("id_accion")
            
            if not id_accion:
                raise CustomException("El campo 'id_accion' es requerido")
            
            seguimiento = self.querys.obtener_seguimiento_por_accion(id_accion)
            return self.tools.output(200, "Seguimiento obtenido exitosamente", seguimiento)
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al obtener seguimiento: {e}")
            raise CustomException(f"Error al obtener seguimiento: {str(e)}")

    def guardar_seguimiento(self, data: dict):
        """
        Guarda el avance de un mes específico.
        
        Args:
            data (dict): {
                "id_accion": 1,
                "mes": 1,  # 1-12
                "valor": 5.5,
                "comentario": "Notas del mes" (opcional)
            }
        """
        try:
            id_accion = data.get("id_accion")
            mes = data.get("mes")
            valor = data.get("valor", 0)
            comentario = data.get("comentario")
            
            if not id_accion:
                raise CustomException("El campo 'id_accion' es requerido")
            
            if mes is None or mes < 1 or mes > 12:
                raise CustomException("El campo 'mes' debe estar entre 1 y 12")
            
            # Guardar seguimiento
            seguimiento = self.querys.upsert_seguimiento(id_accion, mes, valor, comentario)
            
            return self.tools.output(200, "Seguimiento guardado exitosamente", seguimiento)
            
        except CustomException as e:
            raise e
        except Exception as e:
            print(f"Error al guardar seguimiento: {e}")
            raise CustomException(f"Error al guardar seguimiento: {str(e)}")

    # ==================== COORDINADORES Y ZONAS ====================
    
    def obtener_coordinadores_zonas(self, data: dict):
        """
        Obtiene la lista de coordinadores con sus zonas asignadas.
        
        Returns:
            Lista de coordinadores con sus zonas
        """
        try:
            coordinadores = self.querys.obtener_coordinadores_con_zonas()
            
            return self.tools.output(200, "Coordinadores obtenidos exitosamente", coordinadores)
            
        except Exception as e:
            print(f"Error al obtener coordinadores: {e}")
            raise CustomException(f"Error al obtener coordinadores: {str(e)}")
            raise CustomException(f"Error al guardar seguimiento: {str(e)}")

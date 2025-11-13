from sqlalchemy import Column, Integer, String, Text, Numeric, SmallInteger, DateTime, ForeignKey
from sqlalchemy.sql import func
from Config.db import BASE

class IntranetAccionesVentasModel(BASE):
    """
    Modelo SQLAlchemy para la tabla intranet_acciones_ventas.
    Gestiona las acciones SMART del plan de ventas por año.
    """
    __tablename__ = "intranet_acciones_ventas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    id_anio = Column(Integer)
    accion = Column(Text, nullable=False)
    responsable = Column(Integer, nullable=True)  # ID del usuario coordinador de intranet_usuarios_ventas
    zona = Column(String(255), nullable=True)  # Zona del coordinador
    indicador = Column(String(255), nullable=True)
    frecuencia = Column(String(50), nullable=True)
    coordinacion = Column(String(100), nullable=True)  # Coordinación del coordinador
    meta_anual = Column(Numeric(18, 2), nullable=True)
    estado = Column(SmallInteger, default=1, nullable=False)
    fecha_creacion = Column(DateTime, default=func.getdate(), nullable=False)
    fecha_modificacion = Column(DateTime, default=func.getdate(), onupdate=func.getdate(), nullable=False)

    def to_dict(self):
        """Convierte el objeto a diccionario"""
        return {
            "id": self.id,
            "id_anio": self.id_anio,
            "accion": self.accion,
            "responsable": self.responsable,
            "zona": self.zona,
            "indicador": self.indicador,
            "frecuencia": self.frecuencia,
            "coordinacion": self.coordinacion,
            "metaAnual": float(self.meta_anual) if self.meta_anual else 0,
            "estado": self.estado
        }

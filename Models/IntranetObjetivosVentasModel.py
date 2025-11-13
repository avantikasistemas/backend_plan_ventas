from sqlalchemy import Column, Integer, DateTime, SmallInteger, Text, ForeignKey
from sqlalchemy.sql import func
from Config.db import BASE

class IntranetObjetivosVentasModel(BASE):
    """
    Modelo SQLAlchemy para la tabla intranet_objetivos_ventas.
    Gestiona los objetivos estratégicos por año.
    """
    __tablename__ = "intranet_objetivos_ventas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    id_anio = Column(Integer, nullable=False)
    descripcion = Column(Text, nullable=False)
    estado = Column(SmallInteger, default=1, nullable=False)  # 1=activo, 0=inactivo
    fecha_creacion = Column(DateTime, default=func.getdate(), nullable=False)
    fecha_modificacion = Column(DateTime, default=func.getdate(), onupdate=func.getdate(), nullable=False)

    def to_dict(self):
        """Convierte el objeto a diccionario"""
        return {
            "id": self.id,
            "id_anio": self.id_anio,
            "descripcion": self.descripcion,
            "estado": self.estado,
            "fecha_creacion": self.fecha_creacion.isoformat() if self.fecha_creacion else None,
            "fecha_modificacion": self.fecha_modificacion.isoformat() if self.fecha_modificacion else None,
        }

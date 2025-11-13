from sqlalchemy import Column, Integer, DateTime, SmallInteger
from sqlalchemy.sql import func
from Config.db import BASE

class IntranetAniosVentasModel(BASE):
    """
    Modelo SQLAlchemy para la tabla intranet_anios_ventas.
    Gestiona los años disponibles para el plan de ventas.
    """
    __tablename__ = "intranet_anios_ventas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    anio = Column(Integer, nullable=False, unique=True)
    estado = Column(SmallInteger, default=1, nullable=False)  # 1=activo, 0=inactivo
    fecha_creacion = Column(DateTime, default=func.getdate(), nullable=False)
    fecha_modificacion = Column(DateTime, default=func.getdate(), onupdate=func.getdate(), nullable=False)

    def to_dict(self):
        """Convierte el objeto a diccionario"""
        return {
            "id": self.id,
            "anio": self.anio,
            # "estado": self.estado,
            # "fecha_creacion": self.fecha_creacion.isoformat() if self.fecha_creacion else None,
            # "fecha_modificacion": self.fecha_modificacion.isoformat() if self.fecha_modificacion else None,
        }

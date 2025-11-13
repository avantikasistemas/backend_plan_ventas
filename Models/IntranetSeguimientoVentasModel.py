from sqlalchemy import Column, Integer, Numeric, SmallInteger, DateTime, ForeignKey, Text
from sqlalchemy.sql import func
from Config.db import BASE

class IntranetSeguimientoVentasModel(BASE):
    """
    Modelo SQLAlchemy para la tabla intranet_seguimiento_ventas.
    Gestiona el avance mensual de cada acción SMART.
    """
    __tablename__ = "intranet_seguimiento_ventas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    id_accion = Column(Integer)
    mes = Column(SmallInteger, nullable=False)  # 1-12 (Enero-Diciembre)
    valor = Column(Numeric(18, 2), nullable=True, default=0)
    comentario = Column(Text, nullable=True)  # Compromisos, notas, seguimiento del mes
    estado = Column(SmallInteger, default=1, nullable=False)
    fecha_creacion = Column(DateTime, default=func.getdate(), nullable=False)
    fecha_modificacion = Column(DateTime, default=func.getdate(), onupdate=func.getdate(), nullable=False)

    def to_dict(self):
        """Convierte el objeto a diccionario"""
        return {
            "id": self.id,
            "id_accion": self.id_accion,
            "mes": self.mes,
            "valor": float(self.valor) if self.valor else 0,
            "comentario": self.comentario or ""
        }

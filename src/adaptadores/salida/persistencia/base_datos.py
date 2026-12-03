from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    LargeBinary,
    String,
    create_engine,
    func,
)
from sqlalchemy.orm import DeclarativeBase, relationship, sessionmaker


class Base(DeclarativeBase):
    pass


class OrganizadorModelo(Base):
    __tablename__ = "organizadores"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(150), nullable=False)
    correo = Column(String(150), nullable=False, unique=True)


class EventoModelo(Base):
    __tablename__ = "eventos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(200), nullable=False)
    inicio = Column(DateTime, nullable=False)
    lugar = Column(String(200), nullable=False)
    organizador_id = Column(
        Integer, ForeignKey("organizadores.id"), nullable=False
    )
    estado = Column(String(30), nullable=False)
    localidades = relationship(
        "LocalidadModelo",
        back_populates="evento",
        cascade="all, delete-orphan",
        lazy="selectin",
    )


class LocalidadModelo(Base):
    __tablename__ = "localidades"

    id = Column(Integer, primary_key=True, autoincrement=True)
    evento_id = Column(Integer, ForeignKey("eventos.id"), nullable=False)
    nombre = Column(String(120), nullable=False)
    aforo = Column(Integer, nullable=False)
    precio = Column(Integer, nullable=False)
    evento = relationship("EventoModelo", back_populates="localidades")


class CompradorModelo(Base):
    __tablename__ = "compradores"

    id = Column(Integer, primary_key=True, autoincrement=True)
    documento = Column(String(50), nullable=False, unique=True)
    correo = Column(String(150), nullable=False)
    celular = Column(String(50), nullable=False)


class ReservaModelo(Base):
    __tablename__ = "reservas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    comprador_id = Column(
        Integer, ForeignKey("compradores.id"), nullable=False
    )
    evento_id = Column(Integer, ForeignKey("eventos.id"), nullable=False)
    localidad_id = Column(
        Integer, ForeignKey("localidades.id"), nullable=False
    )
    cantidad = Column(Integer, nullable=False)
    precio_unitario = Column(Integer, nullable=False)
    porcentaje_descuento = Column(Integer, nullable=False)
    creada_en = Column(DateTime, nullable=False)
    estado = Column(String(30), nullable=False)


class PagoModelo(Base):
    __tablename__ = "pagos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    reserva_id = Column(Integer, ForeignKey("reservas.id"), nullable=False)
    monto = Column(Integer, nullable=False)
    creado_en = Column(DateTime, nullable=False)
    estado = Column(String(30), nullable=False)
    referencia_externa = Column(String(120), nullable=False, default="")


class BoletaModelo(Base):
    __tablename__ = "boletas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    reserva_id = Column(Integer, ForeignKey("reservas.id"), nullable=False)
    evento_id = Column(Integer, ForeignKey("eventos.id"), nullable=False)
    localidad_id = Column(
        Integer, ForeignKey("localidades.id"), nullable=False
    )
    comprador_id = Column(
        Integer, ForeignKey("compradores.id"), nullable=False
    )
    codigo = Column(String(60), nullable=False, unique=True)
    imagen_qr = Column(LargeBinary, nullable=False)
    estado = Column(String(30), nullable=False)


def crear_fabrica_sesiones(database_url: str):
    kwargs = {}
    if database_url.startswith("sqlite"):
        kwargs["connect_args"] = {"check_same_thread": False}
    motor = create_engine(database_url, **kwargs)
    Base.metadata.create_all(motor)
    return sessionmaker(bind=motor, expire_on_commit=False)


def igual_texto(columna, valor: str):
    return func.lower(columna) == valor.strip().lower()

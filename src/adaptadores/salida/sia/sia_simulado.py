import json
from pathlib import Path

from src.nucleo.dominio.entidades.vinculo import Vinculo
from src.nucleo.puertos.salida.consulta_sia import ConsultaSIA


class SiaSimulado(ConsultaSIA):
    def __init__(self, ruta: Path | str):
        self.ruta = Path(ruta)

    def registrar(self, documento: str, vinculo: Vinculo) -> None:
        datos = self._leer()
        doc = documento.strip()
        lista = datos.get(doc, [])
        if vinculo.value not in lista:
            lista.append(vinculo.value)
        datos[doc] = lista
        self._guardar(datos)

    def consultar_vinculos(self, documento: str) -> set[Vinculo]:
        datos = self._leer()
        valores = datos.get(documento.strip(), [])
        return {Vinculo(v) for v in valores}

    def _leer(self) -> dict[str, list[str]]:
        if not self.ruta.exists():
            return {}
        return json.loads(self.ruta.read_text(encoding="utf-8"))

    def _guardar(self, datos: dict[str, list[str]]) -> None:
        self.ruta.parent.mkdir(parents=True, exist_ok=True)
        texto = json.dumps(datos, indent=2, ensure_ascii=False)
        self.ruta.write_text(texto, encoding="utf-8")

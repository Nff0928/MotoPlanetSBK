"""Gestor de conexiones WebSocket para notificar cambios de citas en tiempo real."""
import json

from fastapi import WebSocket


class ConnectionManager:
    """Mantiene las conexiones activas y difunde eventos de citas a todas ellas."""

    def __init__(self) -> None:
        self.conexiones_activas: list[WebSocket] = []

    async def conectar(self, websocket: WebSocket) -> None:
        await websocket.accept()
        self.conexiones_activas.append(websocket)

    def desconectar(self, websocket: WebSocket) -> None:
        if websocket in self.conexiones_activas:
            self.conexiones_activas.remove(websocket)

    async def difundir(self, evento: dict) -> None:
        """Envía un evento JSON a todos los clientes conectados (admin y trabajadores)."""
        mensaje = json.dumps(evento, default=str)
        for conexion in list(self.conexiones_activas):
            try:
                await conexion.send_text(mensaje)
            except Exception:
                self.desconectar(conexion)


gestor_conexiones = ConnectionManager()

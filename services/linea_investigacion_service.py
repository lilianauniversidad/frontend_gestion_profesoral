"""
linea_investigacion_service.py — Servicio para consumir la API de línea de investigación.
"""
from services.api_client import get_api_client


class LineaInvestigacionService:
    """Servicio para operaciones de línea de investigación."""
    
    def __init__(self):
        self.api = get_api_client()
        self.endpoint = '/api/linea_investigacion'
    
    def get_all(self, limite=1000):
        """Obtener todas las líneas de investigación."""
        return self.api.get(self.endpoint, params={'limite': limite})
    
    def get_by_id(self, id):
        """Obtener una línea de investigación por ID."""
        return self.api.get(f"{self.endpoint}/{id}")
    
    def create(self, data):
        """Crear una nueva línea de investigación."""
        return self.api.post(self.endpoint, data)
    
    def update(self, id, data):
        """Actualizar una línea de investigación."""
        return self.api.put(f"{self.endpoint}/{id}", data)
    
    def delete(self, id):
        """Eliminar una línea de investigación."""
        return self.api.delete(f"{self.endpoint}/{id}")
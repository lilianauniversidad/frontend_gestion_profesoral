"""
beca_service.py - Servicio para conectar con la API de beca.
"""
import requests
from typing import Optional

API_URL = "http://localhost:8000/api/beca"


class BecaService:
    """Servicio para operaciones con la API de beca."""
    
    def __init__(self):
        self.api_url = API_URL
    
    def get_all(self, limite: int = 1000) -> list:
        """Obtiene todas las becas."""
        try:
            response = requests.get(f"{self.api_url}/?limite={limite}")
            if response.status_code == 200:
                return response.json()
            return []
        except Exception as e:
            print(f"Error al obtener becas: {e}")
            return []
    
    def get_by_id(self, estudios: int) -> Optional[dict]:
        """Obtiene una beca por id de estudio."""
        try:
            response = requests.get(f"{self.api_url}/{estudios}")
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Error al obtener beca: {e}")
            return None
    
    def create(self,  dict) -> bool:
        """Crea una nueva beca."""
        try:
            response = requests.post(self.api_url, json=data)
            return response.status_code in [200, 201]
        except Exception as e:
            print(f"Error al crear beca: {e}")
            return False
    
    def update(self, estudios: int,  dict) -> bool:
        """Actualiza una beca."""
        try:
            response = requests.put(f"{self.api_url}/{estudios}", json=data)
            return response.status_code == 200
        except Exception as e:
            print(f"Error al actualizar beca: {e}")
            return False
    
    def delete(self, estudios: int) -> bool:
        """Elimina una beca."""
        try:
            response = requests.delete(f"{self.api_url}/{estudios}")
            return response.status_code == 204
        except Exception as e:
            print(f"Error al eliminar beca: {e}")
            return False
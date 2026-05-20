"""
apoyo_profesoral_service.py - Servicio para conectar con la API de apoyo_profesoral.
"""
import requests
from typing import Optional

API_URL = "http://localhost:8000/api/apoyo_profesoral"


class ApoyoProfesoralService:
    """Servicio para operaciones con la API de apoyo_profesoral."""
    
    def __init__(self):
        self.api_url = API_URL
    
    def get_all(self, limite: int = 1000) -> list:
        """Obtiene todos los apoyos profesorales."""
        try:
            response = requests.get(f"{self.api_url}/?limite={limite}")
            if response.status_code == 200:
                return response.json()
            return []
        except Exception as e:
            print(f"Error al obtener apoyos: {e}")
            return []
    
    def get_by_id(self, estudios: int) -> Optional[dict]:
        """Obtiene un apoyo por id de estudio."""
        try:
            response = requests.get(f"{self.api_url}/{estudios}")
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Error al obtener apoyo: {e}")
            return None
    
    def create(self,  dict) -> bool:
        """Crea un nuevo apoyo profesoral."""
        try:
            response = requests.post(self.api_url, json=data)
            return response.status_code in [200, 201]
        except Exception as e:
            print(f"Error al crear apoyo: {e}")
            return False
    
    def update(self, estudios: int,  dict) -> bool:
        """Actualiza un apoyo profesoral."""
        try:
            response = requests.put(f"{self.api_url}/{estudios}", json=data)
            return response.status_code == 200
        except Exception as e:
            print(f"Error al actualizar apoyo: {e}")
            return False
    
    def delete(self, estudios: int) -> bool:
        """Elimina un apoyo profesoral."""
        try:
            response = requests.delete(f"{self.api_url}/{estudios}")
            return response.status_code == 204
        except Exception as e:
            print(f"Error al eliminar apoyo: {e}")
            return False
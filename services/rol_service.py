"""
rol_service.py - Servicio para conectar con la API de rol.
"""
import requests
from typing import Optional

API_URL = "http://localhost:8000/api/rol"


class RolService:
    """Servicio para operaciones con la API de rol."""
    
    def __init__(self):
        self.api_url = API_URL
    
    def get_all(self, limite: int = 1000) -> list:
        """Obtiene todos los roles."""
        try:
            response = requests.get(f"{self.api_url}/?limite={limite}")
            if response.status_code == 200:
                return response.json()
            return []
        except Exception as e:
            print(f"Error al obtener roles: {e}")
            return []
    
    def get_by_id(self, id: int) -> Optional[dict]:
        """Obtiene un rol por id."""
        try:
            response = requests.get(f"{self.api_url}/{id}")
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Error al obtener rol: {e}")
            return None
    
    def create(self,  dict) -> bool:
        """Crea un nuevo rol."""
        try:
            response = requests.post(self.api_url, json=data)
            return response.status_code in [200, 201]
        except Exception as e:
            print(f"Error al crear rol: {e}")
            return False
    
    def update(self, id: int,  dict) -> bool:
        """Actualiza un rol."""
        try:
            response = requests.put(f"{self.api_url}/{id}", json=data)
            return response.status_code == 200
        except Exception as e:
            print(f"Error al actualizar rol: {e}")
            return False
    
    def delete(self, id: int) -> bool:
        """Elimina un rol."""
        try:
            response = requests.delete(f"{self.api_url}/{id}")
            return response.status_code == 204
        except Exception as e:
            print(f"Error al eliminar rol: {e}")
            return False
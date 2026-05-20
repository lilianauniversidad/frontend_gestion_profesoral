"""
intereses_futuros_service.py - Servicio para conectar con la API de intereses_futuros.
"""
import requests
from typing import Optional
from urllib.parse import quote

API_URL = "http://localhost:8000/api/intereses_futuros"


class InteresesFuturosService:
    """Servicio para operaciones con la API de intereses_futuros."""
    
    def __init__(self):
        self.api_url = API_URL
    
    def get_all(self, limite: int = 1000) -> list:
        """Obtiene todos los registros."""
        try:
            response = requests.get(f"{self.api_url}/?limite={limite}")
            if response.status_code == 200:
                return response.json()
            return []
        except Exception as e:
            print(f"Error al obtener registros: {e}")
            return []
    
    def get_by_id(self, docente: int, termino_clave: str) -> Optional[dict]:
        """Obtiene un registro por PK compuesta."""
        try:
            termino_encoded = quote(termino_clave, safe='')
            response = requests.get(f"{self.api_url}/{docente}/{termino_encoded}")
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"Error al obtener registro: {e}")
            return None
    
    def create(self,  dict) -> bool:
        """Crea un nuevo registro."""
        try:
            response = requests.post(self.api_url, json=data)
            return response.status_code in [200, 201]
        except Exception as e:
            print(f"Error al crear registro: {e}")
            return False
    
    def delete(self, docente: int, termino_clave: str) -> bool:
        """Elimina un registro."""
        try:
            termino_encoded = quote(termino_clave, safe='')
            response = requests.delete(f"{self.api_url}/{docente}/{termino_encoded}")
            return response.status_code == 204
        except Exception as e:
            print(f"Error al eliminar registro: {e}")
            return False
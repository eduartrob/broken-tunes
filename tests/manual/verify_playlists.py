# verify_playlists.py
# Script para verificar Task #65 - Controladores de Listas

import requests
import json

BASE_URL = "http://localhost:5000/api"

def test_playlists():
    print("--- 1. Login ---")
    # Asumiendo que el usuario admin/admin existe (según .env.example)
    login_data = {"email": "admin@example.com", "password": "admin_password"}
    # Nota: El email depende de lo que haya en la DB. 
    # Usaremos los datos creados en Task #64 o registros previos.
    
    # Intento de registro primero para asegurar existencia
    requests.post(f"{BASE_URL}/auth/register", json={
        "name": "Test User",
        "email": "test_playlist@example.com",
        "password": "password123"
    })
    
    r = requests.post(f"{BASE_URL}/auth/login", json={
        "email": "test_playlist@example.com",
        "password": "password123"
    })
    
    if r.status_code != 200:
        print(f"Error en login: {r.text}")
        return
    
    token = r.json().get('token')
    headers = {"Authorization": f"Bearer {token}"}
    print("Login exitoso.")

    print("\n--- 2. Listar Listas ---")
    r = requests.get(f"{BASE_URL}/lists/", headers=headers)
    print(f"Petición GET /lists/: {r.status_code}")
    print(f"Listas iniciales: {json.dumps(r.json(), indent=2)}")

    print("\n--- 3. Crear Nueva Lista ---")
    r = requests.post(f"{BASE_URL}/lists/", headers=headers, json={"name": "Mix 2026"})
    print(f"Petición POST /lists/: {r.status_code}")
    list_id = r.json().get('id')
    print(f"Lista creada con ID: {list_id}")

    print("\n--- 4. Agregar Canción a Lista ---")
    # Asumiendo que existe una canción con ID 1
    r = requests.post(f"{BASE_URL}/lists/{list_id}/songs", headers=headers, json={"songId": 1})
    print(f"Petición POST /lists/{list_id}/songs: {r.status_code}")
    print(r.json())

    print("\n--- 5. Ver Detalles de Lista ---")
    r = requests.get(f"{BASE_URL}/lists/{list_id}", headers=headers)
    print(f"Petición GET /lists/{list_id}: {r.status_code}")
    print(f"Detalles: {json.dumps(r.json(), indent=2)}")

    print("\n--- 6. Eliminar Canción de Lista ---")
    r = requests.delete(f"{BASE_URL}/lists/{list_id}/songs/1", headers=headers)
    print(f"Petición DELETE /lists/{list_id}/songs/1: {r.status_code}")
    print(r.json())

    print("\n--- 7. Eliminar Lista ---")
    r = requests.delete(f"{BASE_URL}/lists/{list_id}", headers=headers)
    print(f"Petición DELETE /lists/{list_id}: {r.status_code}")
    print(r.json())

if __name__ == "__main__":
    test_playlists()

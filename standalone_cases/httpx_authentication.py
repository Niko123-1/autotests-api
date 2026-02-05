import httpx

payload = {
    "email": "test_user@mail.com",
    "password": "test_password"
}

login_response  = httpx.post("http://localhost:8000/api/v1/authentication/login", json=payload)

login_response_data = login_response.json()

# Выводим полученные токены
print("Login response:", login_response_data)
print("Status Code:", login_response.status_code)

# Формируем payload для обновления токена
refresh_payload = {
    "refreshToken": login_response_data["token"]["refreshToken"]
}

# Выполняем запрос на обновление токена
refresh_response = httpx.post("http://localhost:8000/api/v1/authentication/refresh", json=refresh_payload)
refresh_response_data = refresh_response.json()

# Выводим обновленные токены
print("Refresh response:", refresh_response_data)
print("Status Code:", refresh_response.status_code)

headers = {"Authorization": f"Bearer {login_response_data["token"]["accessToken"]}"}


get_me_response = httpx.get("http://localhost:8000/api/v1/users/me", headers=headers)
get_me_response_data = get_me_response.json()

print("Refresh response:", get_me_response_data)
print("Status Code:", get_me_response.status_code)



import requests

base_url ="https://api.github.com"
my_username ="Karyapos"

def test_my_username_exists():
    response = requests.get(f"{base_url}/users/{my_username}")
    assert response.status_code == 200

url = "https://api.github.com/users/Karyapos"

def test_contents():
    response = requests.get(f"{url}")
    data = response.json()
    assert "login" in data
    assert "id" in data
    assert "url" in data
    assert "name" in data
    assert "company" in data
    assert "email" in data
    assert "public_repos" in data

def test_details():
    response = requests.get(f"{url}")
    data = response.json()
    assert data["login"] == "Karyapos"
    assert data["name"] == "Apostolos Karyofyllis"
    assert data["company"] == "Migros"
    assert data["url"] == "https://api.github.com/users/Karyapos"
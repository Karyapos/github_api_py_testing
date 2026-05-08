import requests
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("GITHUB_TOKEN")
BASE_URL ="https://api.github.com"

headers = {"Authorization": f"token {TOKEN}"}
def test_basic_with_auth():
    response = requests.get(f"{BASE_URL}/user", headers=headers)
    data = response.json()
    assert data["name"] == "Apostolos Karyofyllis"
    assert "password" not in data
    assert data["email"] == "karyoapost@gmail.com"

def test_create_repop():
    post = {
        "name": "github_api_py_testing",
        "description": "Basic API testing in the GitHub domain using Pytest. Covers authenticated vs unauthenticated response differences and repository creation",
        "private": False
    }
    response = requests.post(f"{BASE_URL}/user/repos",json=post,headers =headers)
    assert response.status_code==201
    data = response.json()
    assert data["name"]=="github_api_py_testing"
                            
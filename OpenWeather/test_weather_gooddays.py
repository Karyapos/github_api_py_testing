import requests
from datetime import date
basic_url = "https://api.open-meteo.com/v1/forecast"
parameters = {"latitude": 47.3769,"longitude":8.5417,"daily":"weathercode","timezone":"Europe/Zurich"}
def test_access():
    response = requests.get(basic_url,params=parameters)
    assert response.status_code == 200
def test_basic_tests():
    response = requests.get(basic_url,params=parameters)
    data = response.json()
    today=str(date.today())
    assert "timezone" in data
    assert "daily" in data
    assert "time" in data["daily"]
    assert "weathercode" in data["daily"]
    assert today in data["daily"]["time"]

def test_study_or_sunbathe():
    response = requests.get(basic_url,params=parameters)
    data = response.json()["daily"]
    good_days = []
    for x,y in enumerate(data["weathercode"]):
       if y in {0,1,2,3}:
           good_days.append(data["time"][x])
    print(f"You will enjoy the sun on {good_days}")

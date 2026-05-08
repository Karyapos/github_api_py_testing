# Github_and_OpenWeather_API-Pytest

## Summary
One-day side project using Pytest to interact with the [GitHub API](https://api.github.com/) and 
[Open-Meteo weather API](https://api.open-meteo.com/). Covers basic public and authenticated requests, 
response validation, and programmatic repository creation [(this one)](https://github.com/Karyapos/Github_and_OpenWeather_API-Pytest/tree/main).

## What was confirmed (not discovered)
The interesting finding: 
GitHub returns null for email on unauthenticated requests even when the 
email is set to public on the profile.

## Files
[**test_github_public.py**](GitHub/test_github_public.py) : public endpoint, validates profile structure 
and confirms email is null without authentication.

[**test_github_auth.py**](GitHub/test_github_auth.py) : authenticated requests via .env token, unlocks 
email field, confirms no password is ever exposed in API responses.

[**test_weather_zurich.py**](OpenWeather/test_weather_gooddays.py) : 7-day Zurich forecast from Open-Meteo, 
validates response structure and identifies clear sky days.

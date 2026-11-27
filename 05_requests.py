"""Requests: making HTTP requests.
Use case: retrieving data from web APIs.
Install: pip install requests
"""
import requests

url = "https://api.github.com"
try:
    response = requests.get(url, timeout=10)
    print("Status code:", response.status_code)
    print("GitHub API response type:", response.headers.get("content-type"))
except requests.RequestException as error:
    print("Request could not be completed:", error)

import requests

url = 'https://api.sx.org/v2/dir/countries'
params = {
    'apiKey': 'CwPBDEdhURxziq5vGJndKuACWhX2Pq4P'
}
headers = {
    'Content-Type': 'application/json'
}

response = requests.get(url, params=params, headers=headers)
print(response.json())

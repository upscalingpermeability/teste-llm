import requests
from requests.auth import HTTPBasicAuth

# URL corrigida para HTTP
url = "http://192.168.1.202:8000/executar-comando"

# Credenciais
username = "eliaquim.monteiro"
password = "4<&0NE<3v<A#"

# Fazer a requisição
response = requests.get(url, auth=HTTPBasicAuth(username, password))  # HTTPS não está sendo usado

if response.status_code == 200:
    print(response.json())
else:
    print(f"Erro: {response.status_code} - {response.text}")
    
    
#Função para testar API DESENVOLVIDA"

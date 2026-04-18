import json
from datetime import datetime, timedelta

with open('myfile.json') as json_file:
    ourjson = json.load(json_file)

token = ourjson["access_token"]

ahora = datetime.now()

fecha_expiracion = ahora + timedelta(hours=24)

segundos_restantes = int((fecha_expiracion - ahora).total_seconds())

print("Token:", token)
print("Segundos restantes (24 hrs):", segundos_restantes)

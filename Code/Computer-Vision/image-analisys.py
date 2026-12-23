import requests
import json

# Datos de Azure AI Vision
predictionUrl = input("Ingrese el endpoint: ").rstrip("/")
predictionKey = input("Ingrese la key: ")
img = input("Ingrese la URL de la imagen: ")

# Endpoint de Image Analysis
url = (
    predictionUrl
    + "/computervision/imageanalysis:analyze"
    + "?api-version=2024-02-01&features=objects"
)

# Headers
headers = {
    "Ocp-Apim-Subscription-Key": predictionKey,
    "Content-Type": "application/json"
}

# Body
body = {
    "url": img
}

print("\nAnalyzing image...\n")

# Llamar al servicio Azure AI Vision
response = requests.post(
    url,
    headers=headers,
    json=body
)

# Verificar respuesta
response.raise_for_status()

# Obtener resultado JSON
prediction = response.json()

# Mostrar JSON formateado
print(json.dumps(prediction, indent=4, ensure_ascii=False))

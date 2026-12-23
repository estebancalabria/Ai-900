# Clase 04 - 23 de Diciembre del 2026 🎅

# Repaso

* Microsoft foundry
  * Modelos del Catalogo / Generales
    * Desplegar un modelo el AI-foundri
  * Modelos especificos / Pre-Entrenados
    * Language Service : Analisis de texto

---

# Speech

* Iniciar los Laboratorios de XtremeLabs

* Ir a Microsoft Foundry -> Speech Service

* Crear un recurso de Speech
  * Name : speech-ai-90 (nombre unico)
  * SKU : Free

* Estos servicios con modelos pre-entrenados se pruban su propio portal
  * https://speech.microsoft.com/

* Vamos a probar "Vos a TExto en Tiempo Real"
  * Speech-To-Text

* Vamos a probar el recurso invocandolo desde una Api REST

* Crear una carpeta temporal y poner el archivo time.wav descargar de:
  * https://github.com/estebancalabria/Ai-900/blob/main/Microsoft%20Learn/data/speech/time.wav

* Generar el archivo speech.ps1
```
$key= Read-Host "Ingrese la Key del Servicio de Speech"
$region="eastus"


# Code to call Speech to Text API
$wav = "./time.wav"

$headers = @{}
$headers.Add( "Ocp-Apim-Subscription-Key", $key )
$headers.Add( "Content-Type","audio/wav" )


write-host "Analyzing audio..."
$result = Invoke-RestMethod -Method Post `
          -Uri "https://$region.stt.speech.microsoft.com/speech/recognition/conversation/cognitiveservices/v1?language=es-AR" `
          -Headers $headers `
          -InFile $wav

$analysis = $result
Write-Host ("`nYou said '$($analysis.DisplayText)'")
```

> [!NOTE]
> Verificar que coincide con la region donde crearn el recurso

* Abrir una terminal de Powershell
  * Nos paramos en la carpeta donde tenemos time.wav y Speech.ps1
 
* Lo ejecutamos y nos copiamos la key de la seccion overview del recurso de azure

* Vamos a probarlo en python en colab.google.com
  * https://colab.research.google.com/drive/1WvcfkUjYrbKssSNFbENPapoLybPEbuAz?usp=sharing


* Subir el archivo time.wav

```python
import requests
import os

key = input("Ingrese la Key del Servicio de Speech: ")
region = "eastus"

# Archivo de audio
wav = "./time.wav"

# Headers
headers = {
    "Ocp-Apim-Subscription-Key": key,
    "Content-Type": "audio/wav"
}

# Endpoint de Speech to Text
url = f"https://{region}.stt.speech.microsoft.com/speech/recognition/conversation/cognitiveservices/v1?language=es-AR"

print("Analyzing audio...")

# Enviar audio
with open(wav, "rb") as audio:
    response = requests.post(
        url,
        headers=headers,
        data=audio
    )

# Verificar respuesta
response.raise_for_status()

# Obtener resultado
result = response.json()

print(f"\nYou said '{result['DisplayText']}'")
```

# Computer Vision

* Crear un recurso de Computer Vision
  * Name : (unico)
  * SKU : Free

* Ir al portal especifico
  * https://portal.vision.cognitive.azure.com/ 

 * En Google Colab una nueva celda

```
import requests

predictionUrl = input("Ingrese el endpoint")
predictionKey = input("Ingrese la key")
img = input("Ingrese la url de la imagen")

import requests
import json

# Endpoint de Image Analysis
url = (
    predictionUrl.rstrip("/")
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
```

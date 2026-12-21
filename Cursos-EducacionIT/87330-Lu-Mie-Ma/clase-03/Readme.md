# Clase Tres - 21 de diciemrbe del 2026

# Repaso

* Azure
  * Servicios Generales
    * Base de Datos
    * App Web
    * Espacio de Almacenacmiento
  * Micosoft Foundry
    * Servicios de IA de Azure
    * Resumen Servicios
      * https://www.instagram.com/p/DgN6NGAFbRM/?img_index=1
  * Conceptos Generales
    * Resource Groups
    * Subscripciones
    * Policy
* Uso de Fondry desde Codigo
  * Google Cola

# Modelos

* Los modelos Open Source como deepSeek se suelen bajar de HF
  * https://huggingface.co/

# Laboroatorio

* Iniciar la cuenta en XtremeLabs
  * https://labs.xtremelabs.io/
* Iniciar el laboratorio 3b
  * Copiamos el usuari y la clave de Azure
* Logueamos en el portal
  * portal.azure.ai
* Crear un recurso de Micosoft Fondry
  * Name : ai-901-clase-tres
  * RG : (El que viene con el LAB)
* Logueamos en el portal de Microsoft Foundry
  * https://ai.azure.com/
* En el catalogo elegir el modelo
  * gpt-5.4-mini
  * Implemntacion custom
  * Limite de 5000 tks / min

> [!NOTE]
> Mirar siempre las instrucciones de XtremeLabs donde figura exactamente cual es el modelo y los parametros que podemos usar


* Probar el modelo en el playground

* Probar el modelo con codigo desde el google colab

```python
from openai import OpenAI

endpoint = "https://ai-901-clase-tres.services.ai.azure.com/openai/v1"
deployment_name = "gpt-5-mini"
api_key = input("Ingrese su clave de API: ")
prompt = input("Ingrese su prompt")

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

response = client.responses.create(
    model=deployment_name,
    input=prompt,
)

print(f"answer: {response.output[0]}")
```

* Creamos un recurso de Language en Microsft Foundrt
  * Name :lang-ai901-clase-tres

> [!NOTE]
> Los serivicios especializados de Azure tienen todos una capa gratuita que la puedo usar para desarrollar
 
* Acceder al portal de uso
  * https://language.cognitive.azure.com/home
  * Ir a Claificacion de Texto -> Analisis de Sentimiento
      * Probar el analisi con alguna frase como

```      
"El servicio del banco es malisimo"
```

Y me devuelve

<img width="394" height="270" alt="image" src="https://github.com/user-attachments/assets/7a92b8cf-cc02-4a0d-833e-9280ae2c5521" />

* Tambien lo puedo utilizar por codigo

```
import requests

endpoint = "https://lang-ai901-clase-tres.cognitiveservices.azure.com/language/:analyze-text?api-version=2023-04-01"

key = input("Ingrese la key: ")

headers = {
    "Content-Type": "application/json",
    "Ocp-Apim-Subscription-Key": key
}

data = {
    "kind": "SentimentAnalysis",
    "analysisInput": {
        "documents": [
            {
                "id": "documentId",
                "text": "El servicio del banco es malisimo",
                "language": "es"
            }
        ]
    },
    "parameters": {
        "opinionMining": True
    }
}

respuesta = requests.post(endpoint, headers=headers, json=data)

print(respuesta.status_code)
print(respuesta.json())
```

* Todos los codigos tienen:
  * Endpoint
  * Key

* Ademas del analisis de sentimiento hay otros servicios como extraccion de palabrias clave

```
import requests

endpoint = "https://lang-ai901-clase-tres.cognitiveservices.azure.com/language/:analyze-text?api-version=2023-04-01"

key = input("Ingrese la key: ")

headers = {
    "Content-Type": "application/json",
    "Ocp-Apim-Subscription-Key": key
}

data = {
    "kind": "EntityRecognition",
    "analysisInput": {
        "documents": [
            {
                "id": "documentId",
                "text": "El servicio de trenes de larga distnacia entre Retiro y Tigre se encuentra suspendido por tareas de mantenimiento en las vias de ferrocarril",
                "language": "es"
            }
        ]
    }
}

respuesta = requests.post(endpoint, headers=headers, json=data)

print(respuesta.status_code)
print(respuesta.json())
```


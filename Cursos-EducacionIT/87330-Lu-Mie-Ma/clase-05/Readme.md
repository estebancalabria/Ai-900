# Clase Cinco - 28 de Diciembre del 2026

# Repaso

* Modelos Pre-Entrenados
  * Speech
    * Text-To-Speech
    * Speech-To-Text
  * Computer Vision
    * Analisi de imagenes
* Utilizar los modelos desde
  * Python
  * PowerShell

# Crear nuestros propios Modelos

* Machine Learning
 * Permite un enorono para entrenar modelos
 * Permite reservar capacidad de computo (y no usar el hardware local)
 * Permite un entorno de trabajo colaborativo

* Practica
 * Portal De Azure
  * Microsoft Foundry
   * Machine Learning
    * Crear un recurso de ML

* Ir al portal de Machine Learning
 * https://ml.azure.com/
 * Definir la capacida de computo necesaria
 * De permiten entrenar nuestros propios modelos
   * En un notebook en python
   * De forma visual en un designer

<img width="1100" height="731" alt="image" src="https://github.com/user-attachments/assets/02552e05-9354-4fbd-b4ac-b0ab0aa427ad" />

# Entrenar nuestro modelo con Cutom Vision

* Objetivo
  * Entrenar un modelo para clasificar imagenes
    * Reconocer productos defectuosos de una linea de produccion
    * Reconcer plantas en una plaga con un cultivo

* Crear el recurso de Custom Vision
 *  Microsoft Foundry
  * Custom Vision
   * Creo el recurso

* Ir al portal especifico
 * https://www.customvision.ai/

> [!NOTE]
> Subi a esta carpeta un archivo Animals.zip con las fotos de animales que vamos a usar para entrenar el modelo

* Creamos un proyecto
* Subimos las imagenes de
 * Elefantes
 * Leones
 * Jirafas

* Entrenar el modelo con esas imagenes

* Probar el funcionamiento del modelo

* Publicar el modelo

* Utilizamos este codigo para predecir

```
import requests

# Prediction URL
prediction_url = "https://cusaz901clase05-prediction.cognitiveservices.azure.com/customvision/v3.0/Prediction/554f4ff9-223f-4df3-9854-adf7bf30faf9/classify/iterations/Iteration1/url"

# Prediction Key
prediction_key = "......"

# Solicitar URL de la imagen
image_url = input("Ingrese la URL de la imagen: ")

# Headers
headers = {
    "Prediction-Key": prediction_key,
    "Content-Type": "application/json"
}

# Body
body = {
    "Url": image_url
}

# Enviar solicitud
response = requests.post(
    prediction_url,
    headers=headers,
    json=body
)

# Mostrar clasificación
if response.status_code == 200:

    result = response.json()

    predictions = sorted(
        result["predictions"],
        key=lambda x: x["probability"],
        reverse=True
    )

    print("\nClasificación de la imagen")
    print("=" * 40)

    for prediction in predictions:
        print(
            f"{prediction['tagName']}: "
            f"{prediction['probability']:.2%}"
        )

else:
    print("Error:", response.status_code)
    print(response.text)
```

* Si lo ejectuamos en colan (Con la KEY) no s devuelve

```
Ingrese la URL de la imagen: https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e0/Giraffa_camelopardalis_angolensis.jpg/960px-Giraffa_camelopardalis_angolensis.jpg?utm_source=es.wikipedia.org&utm_campaign=index&utm_content=thumbnail

Clasificación de la imagen
========================================
Giraffe: 98.63%
Elephant: 0.94%
Lion: 0.43%
```

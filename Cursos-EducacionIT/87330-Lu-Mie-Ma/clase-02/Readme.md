# Clase 02 - 16 de Diciembre 2026

# Repaso

* Acceso a XtremeLabs
* Portal de Azure
  * https://portal.azure.com
  * Servicios de Microsoft Foundry
    * Generalmente Se administra desde el portal y se utiliza desde otra web
    * Servicios Generales
      * Agentes de IA (Fondry)
        * Miscrosoft Fondry
        * Desplegar Modelos
    * Servicios Especificos
      * Machine Learning
      * Translator
      * Computer Vision
        * Modelos Entrenados
        * Entrenar nuestro modelos
      * Face Api
      * Language Services
      * Speech Service
      * Document Intelligence (OCR)
  * Conceptos de Azure
    * Que es Azure
        * "Azure Datace der Tour"
    * Distribuidos los datacenters en el mundo
    * Fundamentos
      * Subscripciones
      * Resource Groups (RG)
      * Cambiar el idioama a Ingles

---

# Microsoft Fourdry

* Crear un recurso de Fondry
  * Elegir RG
  * Poner nombre
    * rg-az901-clase-uno
    * El nombre es global y tiene que ser unico
  * Elegir region
* Ingresar al portal https://ai.azure.com/
  * Ver el catalogo de modelo
  * Elijamos uno para desplegar gpt-4o

> [!NOTE]
> XtreLabs no me deja implementar ninguno de los modelos que probamos. El profesor va a crear uno con su cuenta y compartirme la API
 
* Abrir google Colab
  * https://colab.research.google.com/

* Crear un cuaderno nuevo

* Codigo para invocar modelo desde una celda del colab

```python


from openai import OpenAI
import getpass

endpoint = input("Endpoint: ")
api_key = getpass.getpass("API Key: ")
model = input("Nombre del modelo: ")
prompt = input("Prompt: ")

client = OpenAI(
    base_url=endpoint + "/openai/v1/",
    api_key=api_key
)

response = client.responses.create(
    model=model,
    input=prompt
)

print("\nModelo:", response.output_text)

```

* Vamos a Agentes. Crear un Agente nuevo

* Probar el agente en el playground

<img width="941" height="438" alt="image" src="https://github.com/user-attachments/assets/a6418c99-ad39-4842-bcb4-c0d2ec850eac" />

* 

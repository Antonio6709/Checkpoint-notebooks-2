\# ⚙️ Manual de Operaciones y Quality Gate (RUN.md)



Este documento detalla los requisitos, pasos de ejecución y las pruebas de validación (Quality Gate) para el Agente de Soporte Técnico de TechCorp (Checkpoint 2).



\## 🛠️ 1. Requisitos Previos

\*   Python 3.9 o superior instalado.

\*   Una API Key válida de \[Groq](https://console.groq.com/keys) para acceder al modelo Llama 3.3.

\*   Conexión a internet para las consultas al LLM y la descarga del modelo de embeddings de HuggingFace.



\## 🚀 2. Instrucciones de Ejecución Local

Para aislar las dependencias y evitar conflictos en el sistema operativo, se recomienda utilizar un entorno virtual. Ejecute los siguientes comandos en la terminal (Windows PowerShell):



1\. \*\*Crear y activar el entorno virtual:\*\*

&#x20;  ```powershell

&#x20;  python -m venv env

&#x20;  .\\env\\Scripts\\activate


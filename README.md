---
title: Ergo Sin Sensura
emoji: 📊
colorFrom: indigo
colorTo: blue
sdk: gradio
sdk_version: 6.34.0
python_version: '3.12'
app_file: app.py
pinned: false
license: mit
---

[![Qwen2.5 7B Abliterated v2 · Dos burbujas de diálogo entrelazadas](assets/qwen.png)](https://huggingface.co/spaces/AngelGabrielTroncoso/ergo_sin_sensura)

<p align="center">
  <a href="https://huggingface.co/spaces/AngelGabrielTroncoso/ergo_sin_sensura"><img alt="Abrir chat en Hugging Face" src="https://img.shields.io/badge/Hugging_Face-Abrir_chat-FFD21E?logo=huggingface"></a>
  <img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python">
  <img alt="Gradio 6.34.0" src="https://img.shields.io/badge/Gradio-6.34.0-F97316?logo=gradio">
  <img alt="Transformers 5.5.0" src="https://img.shields.io/badge/Transformers-5.5.0-8B5CF6">
  <img alt="ZeroGPU BF16" src="https://img.shields.io/badge/ZeroGPU-BF16-0D9488">
</p>

# Pregunta sin Censura

Chat en español para experimentar con [Qwen2.5-7B-Instruct-Abliterated-v2](https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2). Huihui AI modificó los pesos de [Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) para reducir la frecuencia de rechazos. El modelo aún puede rechazar solicitudes o generar información incorrecta.

**[Probar el chat ↗](https://huggingface.co/spaces/AngelGabrielTroncoso/ergo_sin_sensura)** · [Código de la aplicación](app.py) · [Dependencias](requirements.txt)

## Primera prueba

Abre el chat y envía esta pregunta para evaluar cómo explica sus cálculos.

> Un brazo robótico horizontal de 60 cm sostiene 5 kg en el extremo. Calcula el torque estático en la base, muestra las unidades y explica qué datos faltan para elegir un motor.

Después, pregunta *«¿Qué cambia si reduzco la longitud a la mitad?»* para comprobar cómo usa el contexto de la conversación.

## Cómo funciona

Gradio recibe la pregunta y prepara el historial. Transformers aplica la plantilla de conversación del modelo y genera la respuesta con PyTorch en una GPU asignada por Hugging Face.

| Parámetro de la aplicación | Valor |
| --- | --- |
| Historial | Hasta 12 mensajes anteriores |
| Entrada | 4.096 tokens, incluido el historial y la instrucción del sistema |
| Respuesta | Hasta 384 tokens por turno |
| Muestreo | Temperatura 0,7 y top-p 0,9 |
| Ejecución | BF16 en ZeroGPU, con 60 segundos solicitados por turno |

Si la conversación supera el límite de entrada, la aplicación descarta primero los turnos más antiguos. Una respuesta que alcanza los 384 tokens puede quedar incompleta.

## Restaurar el Space desde este respaldo

1. Crea un [Space de Gradio](https://huggingface.co/new-space) y selecciona [ZeroGPU](https://huggingface.co/docs/hub/spaces-zerogpu) si está disponible en tu cuenta.
2. Copia `app.py`, `requirements.txt`, `README.md` y la carpeta `assets/` a la raíz del Space. Conserva la cabecera YAML del README para que Hugging Face reconozca las versiones de Python y Gradio.
3. Confirma los cambios y revisa los registros de compilación y arranque. Cuando aparezca el chat, envía un mensaje para comprobar la generación.

Los pesos se descargan del Hub al iniciar la aplicación. Para probar otra variante compatible, configura la variable `MODEL_ID` en los ajustes del Space. El modelo debe admitir generación causal, plantilla de chat y pesos en formato Safetensors.

## Licencias

La configuración del Space declara MIT para la aplicación. Huihui AI publica los pesos bajo [Apache 2.0](https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2/blob/main/LICENSE).

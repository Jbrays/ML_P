# Detector de Somnolencia

Sistema de detección de somnolencia en tiempo real usando OpenCV y TensorFlow.

## Descripción

Detecta el estado de somnolencia analizando los ojos mediante una cámara web. Emite una alarma cuando detecta ojos cerrados por tiempo prolongado.

## Instalación

```bash
git clone https://github.com/Jbrays/ML_P.git
cd ML_P
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Uso

```bash
python detector.py
```

Presiona `q` para salir.

## Requisitos

- Python 3.10+
- Cámara web
- Ver `requirements.txt` para dependencias

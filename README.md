# 🚗 Detector de Somnolencia

Sistema de detección de somnolencia en tiempo real usando visión por computadora y deep learning.

## 📋 Descripción

Este proyecto utiliza OpenCV y TensorFlow para detectar el estado de somnolencia de una persona mediante el análisis de sus ojos en tiempo real a través de una cámara web. El sistema emite una alarma cuando detecta signos de somnolencia prolongada.

## ✨ Características

- ✅ Detección facial en tiempo real
- 👁️ Detección y análisis del estado de los ojos (abiertos/cerrados)
- 🧠 Modelo de deep learning para clasificación
- 🚨 Sistema de alarma con sonido
- 📊 Sistema de puntuación acumulativa
- 🎯 Interfaz visual con OpenCV

## 🛠️ Tecnologías

- Python 3.10.13
- OpenCV 4.12.0
- TensorFlow 2.20.0
- NumPy 2.2.6
- Pygame 2.6.1

## 📦 Instalación

### Requisitos previos

- Python 3.10+ (recomendado usar pyenv)
- Cámara web
- Sistema operativo Linux/macOS/Windows

### Configuración del entorno

1. Clonar el repositorio:
```bash
git clone https://github.com/tu-usuario/detector-somnolencia.git
cd detector-somnolencia
```

2. Configurar Python 3.10 con pyenv (opcional pero recomendado):
```bash
pyenv local 3.10.13
```

3. Crear y activar el entorno virtual:
```bash
python -m venv venv

# En Linux/macOS
source venv/bin/activate

# En Fish shell
source venv/bin/activate.fish

# En Windows
venv\Scripts\activate
```

4. Instalar las dependencias:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## 🚀 Uso

Ejecutar el detector:
```bash
python detector.py
```

**Controles:**
- Presiona `q` para salir del programa

## 📁 Estructura del proyecto

```
detector-somnolencia/
├── detector.py              # Script principal
├── drowsiness_model.h5      # Modelo entrenado
├── alarm.wav               # Archivo de sonido (opcional)
├── requirements.txt        # Dependencias del proyecto
├── .gitignore             # Archivos ignorados por git
├── .python-version        # Versión de Python (pyenv)
└── README.md              # Este archivo
```

## ⚙️ Configuración

Puedes ajustar estos parámetros en `detector.py`:

- `UMBRAL_PELIGRO`: Score necesario para activar la alarma (default: 15)
- `ALARM_SOUND_PATH`: Ruta al archivo de sonido de alarma

## 🎯 Cómo funciona

1. **Captura de video**: Obtiene frames en tiempo real de la cámara
2. **Detección facial**: Usa Haar Cascades para detectar rostros
3. **Detección de ojos**: Identifica la región de los ojos
4. **Clasificación**: El modelo predice si los ojos están abiertos o cerrados
5. **Puntuación**: Incrementa el score cuando los ojos están cerrados
6. **Alarma**: Se activa cuando el score supera el umbral

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👤 Autor

Tu Nombre - [@tu_usuario](https://github.com/tu-usuario)

## 🙏 Agradecimientos

- OpenCV por las herramientas de visión por computadora
- TensorFlow por el framework de deep learning
- La comunidad de código abierto

---

⭐ Si este proyecto te fue útil, no olvides darle una estrella en GitHub

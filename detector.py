import cv2
import tensorflow as tf
import numpy as np
import os

# ===========================
# CONFIGURACIÓN DE LA ALARMA
# ===========================
ALARM_SOUND_PATH = "alarm.wav"
alarm_sound = None

try:
    import pygame
    pygame.mixer.init()
    
    if os.path.exists(ALARM_SOUND_PATH):
        alarm_sound = pygame.mixer.Sound(ALARM_SOUND_PATH)

except Exception as e:
    print("No se pudo cargar pygame o el sonido:", e)


# ===========================
# CARGA DEL MODELO
# ===========================
print("Cargando modelo...")
model = tf.keras.models.load_model("drowsiness_model.h5")
print("¡Modelo cargado!")


# ===========================
# DETECTORES DE CARA Y OJOS
# ===========================
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_eye.xml"
)


# ===========================
# VARIABLES DE ESTADO
# ===========================
cap = cv2.VideoCapture(0)
score = 0
UMBRAL_PELIGRO = 15


# ===========================
# BUCLE PRINCIPAL
# ===========================
while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    height, width = frame.shape[:2]

    # Panel inferior
    cv2.rectangle(frame, (0, height - 50), (200, height), (0, 0, 0), cv2.FILLED)

    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    eyes_status = []

    # --------------------------
    # DETECCIÓN DE CARA Y OJOS
    # --------------------------
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (100, 100, 100), 1)

        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        eyes = eye_cascade.detectMultiScale(roi_gray)

        for (ex, ey, ew, eh) in eyes:
            eye_img = roi_gray[ey:ey+eh, ex:ex+ew]
            
            # Preprocesamiento
            eye_img = cv2.resize(eye_img, (24, 24)) / 255.0
            eye_img = eye_img.reshape(1, 24, 24, 1)

            pred = model.predict(eye_img, verbose=0)[0][0]
            abierto = pred > 0.5

            color = (0, 255, 0) if abierto else (0, 0, 255)
            cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), color, 2)

            eyes_status.append("Abierto" if abierto else "Cerrado")

    # --------------------------
    # LÓGICA DE SOMNOLENCIA
    # --------------------------
    if "Cerrado" in eyes_status and "Abierto" not in eyes_status:
        score += 1
        estado_texto = "Cerrado"
    else:
        score = max(0, score - 1)
        estado_texto = "Abierto"

    cv2.putText(frame, estado_texto, (10, height - 20),
                cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (255, 255, 255), 1)
    cv2.putText(frame, f"Score: {score}", (100, height - 20),
                cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (255, 255, 255), 1)

    # --------------------------
    # ALARMA
    # --------------------------
    if score > UMBRAL_PELIGRO:
        cv2.putText(frame, "¡DESPIERTA!", (width // 2 - 120, height // 2),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)

        if alarm_sound and not pygame.mixer.get_busy():
            alarm_sound.play()
        else:
            print("\a")  # beep del sistema

    # --------------------------
    # MOSTRAR FRAME
    # --------------------------
    cv2.imshow("Detector de Somnolencia", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# ===========================
# LIMPIEZA FINAL
# ===========================
cap.release()
cv2.destroyAllWindows()

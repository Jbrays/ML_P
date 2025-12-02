import cv2
import tensorflow as tf
import numpy as np
import os
import time

# ===========================
# CONFIGURACIÓN
# ===========================
UMBRAL_PELIGRO = 15
MENSAJE_VOZ = "Despierta, peligro"
INTERVALO_ALARMA = 2.0  # segundos entre avisos

# ===========================
# CARGA DEL MODELO
# ===========================
print("Cargando modelo...")
try:
    model = tf.keras.models.load_model("drowsiness_model.h5")
    print("¡Modelo cargado exitosamente!")
except Exception as e:
    print(f"Error al cargar el modelo: {e}")
    exit()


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
# INICIAR CÁMARA
# ===========================
cap = cv2.VideoCapture(0)
score = 0
last_alarm_time = 0

print("Iniciando video... Presiona 'q' para salir.")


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

    faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(25, 25))
    eyes_status = []

    # --------------------------
    # DETECCIÓN DE ROSTRO Y OJOS
    # --------------------------
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (100, 100, 100), 1)

        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        eyes = eye_cascade.detectMultiScale(roi_gray)

        for (ex, ey, ew, eh) in eyes:
            eye_img = cv2.resize(roi_gray[ey:ey+eh, ex:ex+ew], (24, 24))
            eye_img = eye_img / 255.0
            eye_img = eye_img.reshape(1, 24, 24, 1)

            pred = model.predict(eye_img, verbose=0)[0][0]
            abierto = pred > 0.5

            color = (0, 255, 0) if abierto else (0, 0, 255)
            status = "Abierto" if abierto else "Cerrado"
            eyes_status.append(status)

            cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), color, 2)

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

    cv2.putText(frame, f"Peligro: {score}", (100, height - 20),
                cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (255, 255, 255), 1)

    # --------------------------
    # ALERTAS
    # --------------------------
    if score > UMBRAL_PELIGRO:
        # Alerta visual
        cv2.putText(frame, "¡DESPIERTA!", (width // 2 - 150, height // 2),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
        cv2.rectangle(frame, (0, 0), (width, height), (0, 0, 255), 5)

        # Alerta por voz
        now = time.time()
        if now - last_alarm_time > INTERVALO_ALARMA:
            os.system(f'spd-say "{MENSAJE_VOZ}" &')
            print("¡ALARMA ACTIVADA!")
            last_alarm_time = now

    # Mostrar ventana
    cv2.imshow("Detector de Somnolencia", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


# ===========================
# LIMPIEZA FINAL
# ===========================
cap.release()
cv2.destroyAllWindows()

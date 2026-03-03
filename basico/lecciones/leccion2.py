#utilizar la camara para video

import cv2

# Encendemos la cámara web
camara = cv2.VideoCapture(0)

while True:
    # Leemos el fotograma actual
    exito, fotograma = camara.read()
    
    # Si hubo un error y no se pudo leer, rompemos el bucle
    if not exito:
        print("Error al leer la cámara.")
        break
        
    # Mostramos el fotograma en una ventana
    cv2.imshow('Video en vivo', fotograma)
    
    if cv2.waitKey(1) == ord('q'):
        break
# Limpieza al terminar
camara.release() # ¡Importante! Apaga la cámara para que otras apps puedan usarla
cv2.destroyAllWindows()
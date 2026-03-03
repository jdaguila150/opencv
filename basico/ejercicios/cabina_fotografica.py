# Reto 2: La Cabina Fotográfica 📸

# Objetivo: Crea un script que encienda tu cámara web y muestre el video en vivo de forma continua.

# El truco: Añade una condición extra en tu bucle while. Si presionas la tecla 'q', el programa se cierra. Pero si presionas la tecla 'f' (de foto), el programa debe usar cv2.imwrite() para guardar el fotograma actual como mifoto.jpg en tu disco duro, y luego salir del bucle y cerrar la cámara.

import cv2

camara = cv2.VideoCapture(0)
i = 0
while True:
    exito, fotograma = camara.read()

    if not exito:
        print("ERROR AL LEER CAMARA")
        break

    cv2.imshow("Video en vivo", fotograma)

    tecla = cv2.waitKey(1)

    if tecla == ord("f"):
        cv2.imwrite(f"mifoto{i}.jpg", fotograma)
        i+=1

    elif tecla == ord("q"):
        break

camara.release()
cv2.destroyAllWindows()
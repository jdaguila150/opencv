# Reto 2: El Detalle Invertido 🔄
# El objetivo es extraer una zona específica y cambiar su orientación.

# Recorta exactamente el centro de la imagen (un cuadro central de 400x400 píxeles que va de la coordenada 200 a la 600 en ambos ejes).

# Rota ese recorte 90 grados en sentido antihorario (hacia la izquierda). Pista: Piensa cómo se podría llamar la constante de OpenCV si la de la derecha es ROTATE_90_CLOCKWISE.

# Muestra el resultado.

import cv2

imagen = cv2.imread("../../galeria/animales2.jpg")


if imagen is not None:
    dimensiones = imagen.shape
    alto = dimensiones[0]
    ancho = dimensiones[1]
    mitad_alto = alto//2
    mitad_ancho = ancho//2

    recorte = imagen[mitad_alto-200:mitad_alto+200, mitad_ancho-200:mitad_ancho+200]

    rotate = cv2.rotate(recorte, cv2.ROTATE_90_COUNTERCLOCKWISE)

    cv2.imshow("El Detalle Invertido", rotate)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

else: 
    print("ERROR AL CARGAR LA IMAGEN")
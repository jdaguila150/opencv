# Reto 1: El Espejo Deformante 🪞
# El objetivo es alterar la forma y orientación de la imagen completa.

# Carga la imagen.

# Voltéala verticalmente (para que quede de cabeza).

# Redimensiónala para estirarla: debe tener el doble de ancho (1600), pero mantener su altura original (800).

# Muestra el resultado.

import cv2

imagen = cv2.imread("../../galeria/animales2.jpg")

if imagen is not None:
    dimensiones = imagen.shape

    imagen_espejo = cv2.flip(imagen, 0)
    redimensionar = cv2.resize(imagen_espejo, (dimensiones[1]*2, dimensiones[0]))
    cv2.imshow("El Espejo Deformante", redimensionar)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


else:
    print("ERROR AL CARGAR LA IMAGEN")


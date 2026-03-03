# Reto 1: El Visor Automático ⏱️

# Objetivo: Escribe un script que cargue tu imagen conjunto_animales.jpg y la muestre en una ventana.

# El truco: En lugar de esperar infinitamente a que presiones una tecla, haz que la ventana se cierre automáticamente después de exactamente 5 segundos.

# El final: Justo antes de que el script termine, debe guardar una copia exacta de esa imagen en tu computadora, pero ahora llamándose respaldo.png.

import cv2

imagen = cv2.imread("../../galeria/animales2.jpg")

cv2.imshow("Mi primera imagen", imagen)

cv2.waitKey(5000)

cv2.destroyAllWindows()
#Visualizar una imágen

import cv2

# 1. Cargar la imagen
imagen = cv2.imread(r'../galeria/animales2.jpg')

# 2. Mostrar la imagen
cv2.imshow('Mi primera imagen', imagen)

# 3. Pausar la ejecución
cv2.waitKey(0)

# 4. Limpiar y cerrar
cv2.destroyAllWindows()
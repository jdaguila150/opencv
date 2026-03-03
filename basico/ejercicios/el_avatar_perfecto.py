# Reto 3: El Avatar Perfecto 🖼️
# Instrucciones:

# Recorta el cuadrante superior derecho de tu imagen.

# Redimensiona ese recorte a un tamaño de 150x150 píxeles.

# Aplica un espejo horizontal (el que usamos para que parezca que nos vemos en un espejo).

# Guarda el resultado final como un archivo llamado mi_avatar.png.


import cv2

imagen = cv2.imread("../../galeria/animales2.jpg")

if imagen is not None:
    dimensiones = imagen.shape
    alto = dimensiones[0]
    ancho = dimensiones[1]

    recorte = imagen[0:alto//2, ancho//2:ancho]
    resize = cv2.resize(recorte, (150,150))
    mirror = cv2.flip(resize, 1)

    cv2.imwrite("El Avatar Perfecto.png", mirror)
else:
    print("NO SE PUDO CARGAR LA IMAGEN")

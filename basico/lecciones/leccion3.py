import cv2

# Cargar la imagen original (asumiendo tamaño de 800x800 para el ejemplo del recorte)
imagen = cv2.imread("../../galeria/animales2.jpg")

dimensiones = imagen.shape

print("alto ", dimensiones[0])
print("ancho ", dimensiones[1])
print("canales ", dimensiones[2])

if imagen is not None:
    # --- 1. RECORTAR (Cropping) ✂️ ---
    # Cuadrante inferior derecho: Y va de 400 a 800, X va de 400 a 800
    #Recuerda el orden: [rango_Y, rango_X]
    recorte = imagen[400:800, 400:800]

    # --- 2. REDIMENSIONAR (Resizing) 📏 ---
    # Tomamos el recorte anterior y lo reducimos a un cuadro de 200x200
    # dimensiones = imagen.shape nos da los datos en orden (Alto, Ancho)
    recorte_pequeno = cv2.resize(recorte, (200, 200))

    # --- 3. VOLTEAR (Flipping) 🪞 ---
    # 1 = Espejo horizontal, 0 = Espejo vertical
    imagen_espejo = cv2.flip(imagen, 1)

    # --- 4. ROTAR (Rotating) 🔄 ---
    # Rotamos la imagen original 90 grados a la derecha
    imagen_rotada = cv2.rotate(imagen, cv2.ROTATE_90_CLOCKWISE)

    # Mostrar todos los resultados en ventanas separadas
    cv2.imshow('1. Imagen Original', imagen)
    cv2.imshow('2. Recorte Redimensionado', recorte_pequeno)
    cv2.imshow('3. Efecto Espejo', imagen_espejo)
    cv2.imshow('4. Rotada 90 grados', imagen_rotada)

    # Esperar tecla para cerrar
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("❌ Error al cargar la imagen.")
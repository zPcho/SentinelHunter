from PIL import Image, ImageDraw, ImageFont

def create_logo():
    # Tamaño del icono (256x256 para alta resolución)
    size = (256, 256)
    
    # Crear imagen con fondo transparente
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Colores
    color_shield = (20, 20, 30)       # Azul oscuro casi negro
    color_border = (0, 229, 255)      # Cyan neón
    color_symbol = (255, 59, 48)      # Rojo alerta
    
    # 1. Dibujar Escudo (Shield Shape)
    # Puntos para un escudo estilizado
    points = [
        (128, 20),   # Top center
        (220, 60),   # Top right
        (220, 160),  # Middle right (curved down)
        (128, 240),  # Bottom center (point)
        (36, 160),   # Middle left
        (36, 60)     # Top left
    ]
    
    # Relleno del escudo
    draw.polygon(points, fill=color_shield)
    
    # Borde del escudo (Grosor 8px)
    draw.line(points + [points[0]], fill=color_border, width=8)
    
    # 2. Dibujar Radar / Ojo en el centro
    center = (128, 128)
    radius_outer = 60
    radius_inner = 25
    
    # Círculo externo (Radar)
    bbox_outer = (center[0]-radius_outer, center[1]-radius_outer, center[0]+radius_outer, center[1]+radius_outer)
    draw.ellipse(bbox_outer, outline=color_border, width=5)
    
    # Punto central (Ojo/Amenaza detectada)
    bbox_inner = (center[0]-radius_inner, center[1]-radius_inner, center[0]+radius_inner, center[1]+radius_inner)
    draw.ellipse(bbox_inner, fill=color_symbol)
    
    # 3. Detalles "Cyber" (Líneas decorativas)
    # Crosshair
    draw.line((128, 90, 128, 110), fill=color_border, width=3) # Top
    draw.line((128, 146, 128, 166), fill=color_border, width=3) # Bottom
    draw.line((90, 128, 110, 128), fill=color_border, width=3) # Left
    draw.line((146, 128, 166, 128), fill=color_border, width=3) # Right

    # Guardar como ICO
    try:
        img.save("icon.ico", format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
        print("Icono 'icon.ico' generado exitosamente.")
    except Exception as e:
        print(f"Error al guardar icono: {e}")

if __name__ == "__main__":
    create_logo()

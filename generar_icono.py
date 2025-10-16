"""
Script para generar un ícono simple para la aplicación
Creado por: Antonio Az
Ejecutar: python generar_icono.py
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    import os
    
    def crear_icono():
        """Crea un ícono simple con las iniciales SIM"""
        # Crear imagen de 256x256 con fondo degradado azul
        size = 256
        img = Image.new('RGB', (size, size), color='#2c3e50')
        draw = ImageDraw.Draw(img)
        
        # Dibujar degradado simple (fondo)
        for y in range(size):
            color_val = int(44 + (52 * y / size))  # De #2c3e50 a más claro
            draw.line([(0, y), (size, y)], fill=(color_val, color_val + 18, color_val + 30))
        
        # Dibujar círculo decorativo
        margin = 20
        draw.ellipse([margin, margin, size-margin, size-margin], 
                     fill='#3498db', outline='#2980b9', width=8)
        
        # Texto "SIM" (Simulación)
        try:
            # Intentar usar fuente del sistema
            font = ImageFont.truetype("arial.ttf", 100)
        except:
            # Si falla, usar fuente por defecto
            font = ImageFont.load_default()
        
        text = "SIM"
        # Obtener el tamaño del texto
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Centrar el texto
        position = ((size - text_width) // 2, (size - text_height) // 2 - 10)
        
        # Dibujar sombra del texto
        shadow_offset = 3
        draw.text((position[0] + shadow_offset, position[1] + shadow_offset), 
                 text, fill='#000000', font=font)
        
        # Dibujar texto principal
        draw.text(position, text, fill='#ffffff', font=font)
        
        # Dibujar subtítulo "AAz" (Antonio Az)
        try:
            subfont = ImageFont.truetype("arial.ttf", 35)
        except:
            subfont = ImageFont.load_default()
        
        subtext = "AAz"
        bbox_sub = draw.textbbox((0, 0), subtext, font=subfont)
        subtext_width = bbox_sub[2] - bbox_sub[0]
        sub_position = ((size - subtext_width) // 2, position[1] + text_height + 10)
        
        # Sombra subtítulo
        draw.text((sub_position[0] + 2, sub_position[1] + 2), 
                 subtext, fill='#000000', font=subfont)
        # Subtítulo
        draw.text(sub_position, subtext, fill='#ecf0f1', font=subfont)
        
        # Guardar como ICO (Windows)
        if os.name == 'nt':
            img.save('icon.ico', format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
            print("✓ Icono guardado como: icon.ico")
        
        # Guardar como PNG (multiplataforma)
        img.save('icon.png', format='PNG')
        print("✓ Icono guardado como: icon.png")
        
        print("\n¡Ícono generado exitosamente!")
        print("Con firma de: Antonio Az")
        print("\nEl acceso directo se creará automáticamente")
        print("al ejecutar run.bat o run.sh por primera vez.")
        
    if __name__ == "__main__":
        print("=" * 50)
        print("Generador de Ícono - Sistema de Simulación")
        print("Creado por: Antonio Az")
        print("=" * 50)
        print("\nGenerando ícono personalizado...")
        print("-" * 50)
        crear_icono()
        
except ImportError:
    print("ERROR: Se requiere la biblioteca Pillow")
    print("\nInstalar con:")
    print("  pip install Pillow")
    print("\nAlternativamente:")
    print("El sistema funcionará sin ícono personalizado")
    print("usando un ícono genérico de Windows")
"""
Sistema de Simulación de Variables Aleatorias y Monte Carlo
Punto de entrada de la aplicación
"""

import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from gui.main_window import VentanaPrincipal


def main():
    """Función principal que inicializa la aplicación"""
    try:
        # Habilitar high DPI scaling
        QApplication.setHighDpiScaleFactorRoundingPolicy(
            Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
        )
        
        # Crear la aplicación
        aplicacion = QApplication(sys.argv)
        aplicacion.setApplicationName("Sistema de Simulación")
        aplicacion.setOrganizationName("Antonio Az")
        
        # Crear y mostrar la ventana principal
        ventana = VentanaPrincipal()
        ventana.show()
        
        # Ejecutar el loop de eventos
        sys.exit(aplicacion.exec())
        
    except Exception as e:
        print(f"Error fatal al iniciar la aplicación: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
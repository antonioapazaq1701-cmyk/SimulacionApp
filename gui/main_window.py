"""
Ventana principal de la aplicación con sistema de pestañas
"""

from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QTabWidget, QPushButton, QLabel)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QIcon

from gui.random_window import VentanaGeneracionAleatoria
from gui.ajuste_window import VentanaAnalisisAjuste
from gui.montecarlo_window import VentanaMonteCarloWindow


class VentanaPrincipal(QMainWindow):
    """Ventana principal con pestañas y cambio de tema"""
    
    # Señal para notificar cambio de tema
    tema_cambiado = pyqtSignal(bool)  # True = oscuro, False = claro
    
    def __init__(self):
        super().__init__()
        self.modo_oscuro = False
        self.datos_compartidos = None  # Para compartir datos entre pestañas
        self.inicializar_interfaz()
        self.aplicar_tema()
        
    def inicializar_interfaz(self):
        """Inicializa la interfaz de usuario"""
        self.setWindowTitle("Sistema de Simulación de Variables Aleatorias y Monte Carlo")
        self.setGeometry(100, 100, 1600, 800)
        
        # Widget central
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        
        # Layout principal
        layout_principal = QVBoxLayout(widget_central)
        layout_principal.setContentsMargins(0, 0, 0, 0)
        layout_principal.setSpacing(0)
        
        # Header con título y botón de tema
        encabezado = self.crear_encabezado()
        layout_principal.addWidget(encabezado)
        
        # Crear el sistema de pestañas
        self.pestanas = QTabWidget()
        self.pestanas.setTabPosition(QTabWidget.TabPosition.North)
        self.pestanas.setDocumentMode(True)
        
        # Crear las pestañas
        self.crear_pestanas()
        
        layout_principal.addWidget(self.pestanas)
        
    def crear_encabezado(self):
        """Crea el header con título y botón de tema"""
        encabezado = QWidget()
        encabezado.setObjectName("encabezado")
        layout_encabezado = QHBoxLayout(encabezado)
        layout_encabezado.setContentsMargins(20, 15, 20, 15)
        
        # Título
        titulo = QLabel("Sistema de Simulación")
        titulo.setObjectName("tituloPrincipal")
        layout_encabezado.addWidget(titulo)
        
        layout_encabezado.addStretch()
        
        # Botón de cambio de tema
        self.boton_tema = QPushButton("🌙 Tema Oscuro")
        self.boton_tema.setObjectName("botonTema")
        self.boton_tema.setCursor(Qt.CursorShape.PointingHandCursor)
        self.boton_tema.clicked.connect(self.alternar_tema)
        layout_encabezado.addWidget(self.boton_tema)
        
        return encabezado
        
    def crear_pestanas(self):
        """Crea las tres pestañas principales"""
        
        # Pestaña 1: Generar Variables
        self.ventana_generacion = VentanaGeneracionAleatoria()
        self.ventana_generacion.datos_generados.connect(self.recibir_datos_generados)
        self.pestanas.addTab(self.ventana_generacion, "📊 Generar Variables")
        
        # Pestaña 2: Análisis y Ajuste
        self.ventana_ajuste = VentanaAnalisisAjuste()
        self.ventana_ajuste.analisis_completado.connect(self.recibir_analisis_completado)
        self.pestanas.addTab(self.ventana_ajuste, "📈 Análisis y Ajuste")
        
        # Pestaña 3: Monte Carlo
        self.ventana_montecarlo = VentanaMonteCarloWindow()
        self.pestanas.addTab(self.ventana_montecarlo, "🎲 Monte Carlo")
        
    def recibir_datos_generados(self, datos, tipo_distribucion, parametros):
        """Recibe los datos generados desde la primera pestaña"""
        self.datos_compartidos = {
            'datos': datos,
            'tipo': tipo_distribucion,
            'parametros': parametros
        }
        # Actualizar ventana de ajuste con los datos
        self.ventana_ajuste.actualizar_datos_previos(datos, tipo_distribucion, parametros)
        # Cambiar automáticamente a la pestaña de análisis
        self.pestanas.setCurrentIndex(1)
    
    def recibir_analisis_completado(self, info):
        """Recibe los resultados del análisis"""
        self.datos_compartidos.update(info)
        # Cambiar a pestaña Monte Carlo cuando esté implementada
        self.pestanas.setCurrentIndex(2)
        
    def alternar_tema(self):
        """Alterna entre tema claro y oscuro"""
        self.modo_oscuro = not self.modo_oscuro
        self.aplicar_tema()
        self.tema_cambiado.emit(self.modo_oscuro)
        
        # Actualizar tema en las ventanas hijas
        if hasattr(self.ventana_generacion, 'graficador_histograma'):
            self.ventana_generacion.graficador_histograma.cambiar_tema(self.modo_oscuro)
        self.ventana_ajuste.cambiar_tema(self.modo_oscuro)
        self.ventana_montecarlo.cambiar_tema(self.modo_oscuro)
        
    def aplicar_tema(self):
        """Aplica el tema seleccionado"""
        if self.modo_oscuro:
            self.boton_tema.setText("☀️ Tema Claro")
            self.setStyleSheet(self.obtener_tema_oscuro())
        else:
            self.boton_tema.setText("🌙 Tema Oscuro")
            self.setStyleSheet(self.obtener_tema_claro())
            
    def obtener_tema_claro(self):
        """Retorna el stylesheet para tema claro"""
        return """
            /* Estilos generales */
            QMainWindow {
                background-color: #f5f5f5;
            }
            
            /* Header */
            #encabezado {
                background-color: #ffffff;
                border-bottom: 2px solid #e0e0e0;
            }
            
            #tituloPrincipal {
                font-size: 24px;
                font-weight: bold;
                color: #2c3e50;
            }
            
            #botonTema {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 8px 20px;
                border-radius: 6px;
                font-size: 14px;
                font-weight: 500;
            }
            
            #botonTema:hover {
                background-color: #2980b9;
            }
            
            /* Pestañas */
            QTabWidget::pane {
                border: none;
                background-color: #f5f5f5;
            }
            
            QTabBar::tab {
                background-color: #e0e0e0;
                color: #2c3e50;
                padding: 12px 30px;
                margin-right: 2px;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
                font-size: 14px;
                font-weight: 500;
            }
            
            QTabBar::tab:selected {
                background-color: #ffffff;
                color: #3498db;
            }
            
            QTabBar::tab:hover:!selected {
                background-color: #d0d0d0;
            }
            
            /* Labels y textos */
            QLabel {
                color: #2c3e50;
                font-size: 14px;
            }
            
            #tituloSeccion {
                font-size: 22px;
                font-weight: bold;
                color: #2c3e50;
                margin-bottom: 15px;
            }
            
            #subtituloSeccion {
                font-size: 16px;
                font-weight: bold;
                color: #34495e;
                margin-top: 10px;
                margin-bottom: 8px;
            }
            
            /* Tarjetas de distribución */
            #tarjetaDistribucion {
                background-color: #ffffff;
                border: 2px solid #e0e0e0;
                border-radius: 10px;
                padding: 20px;
                min-width: 280px;
                max-width: 400px;
            }
            
            #tarjetaDistribucion:hover {
                border-color: #3498db;
                background-color: #f8f9fa;
            }
            
            #tarjetaDistribucion[seleccionada="true"] {
                border-color: #3498db;
                background-color: #e3f2fd;
                border-width: 3px;
            }
            
            #nombreDistribucion {
                color: #2c3e50;
                font-size: 18px;
            }
            
            #descripcionDistribucion {
                color: #5a6c7d;
                font-size: 13px;
                margin-top: 5px;
            }
            
            #ejemploDistribucion {
                color: #7f8c8d;
                font-size: 12px;
                font-style: italic;
                margin-top: 8px;
            }
            
            /* Contenedores */
            #contenedorDistribuciones, #contenedorConfiguracion, #contenedorResultados {
                background-color: #ffffff;
                border-radius: 10px;
                padding: 20px;
                margin-bottom: 15px;
            }
            
            /* Botones */
            QPushButton {
                padding: 10px 20px;
                border-radius: 6px;
                font-size: 14px;
                font-weight: 500;
                border: none;
            }
            
            #botonPrimario {
                background-color: #3498db;
                color: white;
            }
            
            #botonPrimario:hover {
                background-color: #2980b9;
            }
            
            #botonSecundario {
                background-color: #95a5a6;
                color: white;
            }
            
            #botonSecundario:hover {
                background-color: #7f8c8d;
            }
            
            #botonSecundario:disabled {
                background-color: #bdc3c7;
            }
            
            #botonExito {
                background-color: #27ae60;
                color: white;
            }
            
            #botonExito:hover {
                background-color: #229954;
            }
            
            #botonExito:disabled {
                background-color: #a9dfbf;
            }
            
            #botonAdvertencia {
                background-color: #e74c3c;
                color: white;
            }
            
            #botonAdvertencia:hover {
                background-color: #c0392b;
            }
            
            /* Inputs */
            QLineEdit, QSpinBox, QDoubleSpinBox {
                padding: 8px;
                border: 1px solid #bdc3c7;
                border-radius: 4px;
                background-color: #ffffff;
                color: #2c3e50;
            }
            
            QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {
                border-color: #3498db;
            }
            
            QLineEdit:disabled {
                background-color: #ecf0f1;
                color: #95a5a6;
            }
            
            /* Checkbox */
            QCheckBox {
                color: #2c3e50;
                spacing: 8px;
            }
            
            /* Slider */
            QSlider::groove:horizontal {
                height: 6px;
                background: #e0e0e0;
                border-radius: 3px;
            }
            
            QSlider::handle:horizontal {
                background: #3498db;
                width: 18px;
                height: 18px;
                margin: -6px 0;
                border-radius: 9px;
            }
            
            QSlider::handle:horizontal:hover {
                background: #2980b9;
            }
            
            /* Tabla */
            QTableWidget {
                background-color: #ffffff;
                border: 1px solid #e0e0e0;
                border-radius: 4px;
                gridline-color: #e0e0e0;
            }
            
            QTableWidget::item {
                padding: 5px;
                color: #2c3e50;
            }
            
            QHeaderView::section {
                background-color: #ecf0f1;
                padding: 8px;
                border: none;
                font-weight: bold;
                color: #2c3e50;
            }
        """
        
    def obtener_tema_oscuro(self):
        """Retorna el stylesheet para tema oscuro"""
        return """
            /* Estilos generales */
            QMainWindow {
                background-color: #1e1e1e;
            }
            
            /* Header */
            #encabezado {
                background-color: #2d2d2d;
                border-bottom: 2px solid #3d3d3d;
            }
            
            #tituloPrincipal {
                font-size: 24px;
                font-weight: bold;
                color: #e0e0e0;
            }
            
            #botonTema {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 8px 20px;
                border-radius: 6px;
                font-size: 14px;
                font-weight: 500;
            }
            
            #botonTema:hover {
                background-color: #2980b9;
            }
            
            /* Pestañas */
            QTabWidget::pane {
                border: none;
                background-color: #1e1e1e;
            }
            
            QTabBar::tab {
                background-color: #2d2d2d;
                color: #b0b0b0;
                padding: 12px 30px;
                margin-right: 2px;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
                font-size: 14px;
                font-weight: 500;
            }
            
            QTabBar::tab:selected {
                background-color: #3d3d3d;
                color: #3498db;
            }
            
            QTabBar::tab:hover:!selected {
                background-color: #353535;
            }
            
            /* Labels y textos */
            QLabel {
                color: #e0e0e0;
                font-size: 14px;
            }
            
            #tituloSeccion {
                font-size: 22px;
                font-weight: bold;
                color: #e0e0e0;
                margin-bottom: 15px;
            }
            
            #subtituloSeccion {
                font-size: 16px;
                font-weight: bold;
                color: #b0b0b0;
                margin-top: 10px;
                margin-bottom: 8px;
            }
            
            /* Tarjetas de distribución */
            #tarjetaDistribucion {
                background-color: #2d2d2d;
                border: 2px solid #3d3d3d;
                border-radius: 10px;
                padding: 20px;
                min-width: 280px;
                max-width: 400px;
            }
            
            #tarjetaDistribucion:hover {
                border-color: #3498db;
                background-color: #353535;
            }
            
            #tarjetaDistribucion[seleccionada="true"] {
                border-color: #3498db;
                background-color: #1a3a52;
                border-width: 3px;
            }
            
            #nombreDistribucion {
                color: #e0e0e0;
                font-size: 18px;
            }
            
            #descripcionDistribucion {
                color: #a0a0a0;
                font-size: 13px;
                margin-top: 5px;
            }
            
            #ejemploDistribucion {
                color: #808080;
                font-size: 12px;
                font-style: italic;
                margin-top: 8px;
            }
            
            /* Contenedores */
            #contenedorDistribuciones, #contenedorConfiguracion, #contenedorResultados {
                background-color: #2d2d2d;
                border-radius: 10px;
                padding: 20px;
                margin-bottom: 15px;
            }
            
            /* Botones */
            QPushButton {
                padding: 10px 20px;
                border-radius: 6px;
                font-size: 14px;
                font-weight: 500;
                border: none;
            }
            
            #botonPrimario {
                background-color: #3498db;
                color: white;
            }
            
            #botonPrimario:hover {
                background-color: #2980b9;
            }
            
            #botonSecundario {
                background-color: #5a6c7d;
                color: white;
            }
            
            #botonSecundario:hover {
                background-color: #4a5c6d;
            }
            
            #botonSecundario:disabled {
                background-color: #3d3d3d;
                color: #666666;
            }
            
            #botonExito {
                background-color: #27ae60;
                color: white;
            }
            
            #botonExito:hover {
                background-color: #229954;
            }
            
            #botonExito:disabled {
                background-color: #3d3d3d;
                color: #666666;
            }
            
            #botonAdvertencia {
                background-color: #e74c3c;
                color: white;
            }
            
            #botonAdvertencia:hover {
                background-color: #c0392b;
            }
            
            /* Inputs */
            QLineEdit, QSpinBox, QDoubleSpinBox {
                padding: 8px;
                border: 1px solid #3d3d3d;
                border-radius: 4px;
                background-color: #2d2d2d;
                color: #e0e0e0;
            }
            
            QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {
                border-color: #3498db;
            }
            
            QLineEdit:disabled {
                background-color: #1e1e1e;
                color: #666666;
            }
            
            /* Checkbox */
            QCheckBox {
                color: #e0e0e0;
                spacing: 8px;
            }
            
            /* Slider */
            QSlider::groove:horizontal {
                height: 6px;
                background: #3d3d3d;
                border-radius: 3px;
            }
            
            QSlider::handle:horizontal {
                background: #3498db;
                width: 18px;
                height: 18px;
                margin: -6px 0;
                border-radius: 9px;
            }
            
            QSlider::handle:horizontal:hover {
                background: #2980b9;
            }
            
            /* Tabla */
            QTableWidget {
                background-color: #2d2d2d;
                border: 1px solid #3d3d3d;
                border-radius: 4px;
                gridline-color: #3d3d3d;
                color: #e0e0e0;
            }
            
            QTableWidget::item {
                padding: 5px;
                color: #e0e0e0;
            }
            
            QHeaderView::section {
                background-color: #1e1e1e;
                padding: 8px;
                border: none;
                font-weight: bold;
                color: #e0e0e0;
            }
        """
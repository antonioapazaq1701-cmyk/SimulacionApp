"""
Módulo de generación de variables aleatorias
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QLineEdit, QSlider, QCheckBox,
                             QFrame, QScrollArea, QTableWidget, QTableWidgetItem,
                             QFileDialog, QMessageBox, QTabWidget, QSpinBox,
                             QDoubleSpinBox, QGridLayout)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
import traceback

from core.generador import GeneradorLCG
from core.distribuciones import (DistribucionBinomial, DistribucionPoisson,
                                 DistribucionExponencial, DistribucionNormal)
from utils.plotter import GraficadorHistograma


class VentanaGeneracionAleatoria(QWidget):
    """Ventana para generar variables aleatorias"""
    
    # Señal para notificar que se generaron datos
    datos_generados = pyqtSignal(list, str, dict)  # (datos, tipo_distribucion, parametros)
    
    def __init__(self):
        super().__init__()
        self.distribucion_seleccionada = None
        self.datos_actuales = []
        self.generador = None
        self.parametros_actuales = {}
        self.inicializar_interfaz()
        
    def inicializar_interfaz(self):
        """Inicializa la interfaz de usuario"""
        # Layout principal con scroll
        layout_principal = QVBoxLayout(self)
        layout_principal.setContentsMargins(0, 0, 0, 0)
        
        # Crear scroll area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        
        # Widget contenedor para el scroll
        contenedor_scroll = QWidget()
        layout_contenido = QVBoxLayout(contenedor_scroll)
        layout_contenido.setSpacing(20)
        layout_contenido.setContentsMargins(20, 20, 20, 20)
        
        # Título
        titulo = QLabel("Generación de Variables Aleatorias")
        titulo.setObjectName("tituloSeccion")
        layout_contenido.addWidget(titulo)
        
        # Sección de selección de distribución
        layout_contenido.addWidget(self.crear_seccion_distribuciones())
        
        # Sección de configuración
        self.seccion_configuracion = self.crear_seccion_configuracion()
        layout_contenido.addWidget(self.seccion_configuracion)
        
        # Sección de resultados
        self.seccion_resultados = self.crear_seccion_resultados()
        layout_contenido.addWidget(self.seccion_resultados)
        
        # Botones de acción
        layout_contenido.addWidget(self.crear_botones_accion())
        
        # Agregar stretch al final para que todo quede arriba
        layout_contenido.addStretch()
        
        # Configurar scroll
        scroll_area.setWidget(contenedor_scroll)
        layout_principal.addWidget(scroll_area)
        
    def crear_seccion_distribuciones(self):
        """Crea la sección de selección de distribuciones"""
        contenedor = QFrame()
        contenedor.setObjectName("contenedorDistribuciones")
        layout = QVBoxLayout(contenedor)
        
        # Distribuciones discretas
        label_discretas = QLabel("Distribuciones Discretas")
        label_discretas.setObjectName("subtituloSeccion")
        layout.addWidget(label_discretas)
        
        layout_discretas = QHBoxLayout()
        layout_discretas.setSpacing(15)
        
        # Tarjeta Binomial
        self.tarjeta_binomial = self.crear_tarjeta_distribucion(
            "Binomial",
            "Modela el número de éxitos en n ensayos independientes",
            "Ejemplo: Lanzar una moneda 10 veces",
            "binomial"
        )
        layout_discretas.addWidget(self.tarjeta_binomial)
        
        # Tarjeta Poisson
        self.tarjeta_poisson = self.crear_tarjeta_distribucion(
            "Poisson",
            "Modela eventos raros en un intervalo de tiempo fijo",
            "Ejemplo: Llamadas telefónicas por hora",
            "poisson"
        )
        layout_discretas.addWidget(self.tarjeta_poisson)
        
        layout.addLayout(layout_discretas)
        
        # Distribuciones continuas
        label_continuas = QLabel("Distribuciones Continuas")
        label_continuas.setObjectName("subtituloSeccion")
        layout.addWidget(label_continuas)
        
        layout_continuas = QHBoxLayout()
        layout_continuas.setSpacing(15)
        
        # Tarjeta Exponencial
        self.tarjeta_exponencial = self.crear_tarjeta_distribucion(
            "Exponencial",
            "Modela el tiempo entre eventos en un proceso de Poisson",
            "Ejemplo: Tiempo entre llegadas de clientes",
            "exponencial"
        )
        layout_continuas.addWidget(self.tarjeta_exponencial)
        
        # Tarjeta Normal
        self.tarjeta_normal = self.crear_tarjeta_distribucion(
            "Normal",
            "Distribución en forma de campana, muy común en la naturaleza",
            "Ejemplo: Alturas de personas, errores de medición",
            "normal"
        )
        layout_continuas.addWidget(self.tarjeta_normal)
        
        layout.addLayout(layout_continuas)
        
        return contenedor
        
    def crear_tarjeta_distribucion(self, nombre, descripcion, ejemplo, tipo):
        """Crea una tarjeta seleccionable para una distribución"""
        tarjeta = QFrame()
        tarjeta.setObjectName("tarjetaDistribucion")
        tarjeta.setCursor(Qt.CursorShape.PointingHandCursor)
        tarjeta.setProperty("tipo", tipo)
        tarjeta.setProperty("seleccionada", False)
        
        layout = QVBoxLayout(tarjeta)
        layout.setSpacing(10)
        
        # Nombre de la distribución
        label_nombre = QLabel(nombre)
        label_nombre.setObjectName("nombreDistribucion")
        font = QFont()
        font.setPointSize(16)
        font.setBold(True)
        label_nombre.setFont(font)
        layout.addWidget(label_nombre, alignment=Qt.AlignmentFlag.AlignCenter)
        
        # Descripción
        label_desc = QLabel(descripcion)
        label_desc.setWordWrap(True)
        label_desc.setObjectName("descripcionDistribucion")
        layout.addWidget(label_desc)
        
        # Ejemplo
        label_ejemplo = QLabel(ejemplo)
        label_ejemplo.setWordWrap(True)
        label_ejemplo.setObjectName("ejemploDistribucion")
        layout.addWidget(label_ejemplo)
        
        # Conectar evento de click
        tarjeta.mousePressEvent = lambda event: self.seleccionar_distribucion(tipo)
        
        return tarjeta
        
    def seleccionar_distribucion(self, tipo):
        """Selecciona una distribución"""
        # Deseleccionar todas
        for tarjeta in [self.tarjeta_binomial, self.tarjeta_poisson, 
                       self.tarjeta_exponencial, self.tarjeta_normal]:
            tarjeta.setProperty("seleccionada", False)
            tarjeta.style().unpolish(tarjeta)
            tarjeta.style().polish(tarjeta)
        
        # Seleccionar la actual
        if tipo == "binomial":
            self.tarjeta_binomial.setProperty("seleccionada", True)
            self.tarjeta_binomial.style().unpolish(self.tarjeta_binomial)
            self.tarjeta_binomial.style().polish(self.tarjeta_binomial)
        elif tipo == "poisson":
            self.tarjeta_poisson.setProperty("seleccionada", True)
            self.tarjeta_poisson.style().unpolish(self.tarjeta_poisson)
            self.tarjeta_poisson.style().polish(self.tarjeta_poisson)
        elif tipo == "exponencial":
            self.tarjeta_exponencial.setProperty("seleccionada", True)
            self.tarjeta_exponencial.style().unpolish(self.tarjeta_exponencial)
            self.tarjeta_exponencial.style().polish(self.tarjeta_exponencial)
        elif tipo == "normal":
            self.tarjeta_normal.setProperty("seleccionada", True)
            self.tarjeta_normal.style().unpolish(self.tarjeta_normal)
            self.tarjeta_normal.style().polish(self.tarjeta_normal)
        
        self.distribucion_seleccionada = tipo
        self.actualizar_parametros_distribucion()
        
    def crear_seccion_configuracion(self):
        """Crea la sección de configuración"""
        contenedor = QFrame()
        contenedor.setObjectName("contenedorConfiguracion")
        layout = QVBoxLayout(contenedor)
        
        # Configuración de semilla
        grupo_semilla = QFrame()
        layout_semilla = QHBoxLayout(grupo_semilla)
        
        self.check_semilla_manual = QCheckBox("Usar semilla personalizada")
        self.check_semilla_manual.toggled.connect(self.toggle_semilla_manual)
        layout_semilla.addWidget(self.check_semilla_manual)
        
        self.input_semilla = QLineEdit()
        self.input_semilla.setPlaceholderText("Ingrese la semilla (número entero)")
        self.input_semilla.setEnabled(False)
        layout_semilla.addWidget(self.input_semilla)
        
        layout.addWidget(grupo_semilla)
        
        # Cantidad de números a generar
        grupo_cantidad = QFrame()
        layout_cantidad = QVBoxLayout(grupo_cantidad)
        
        label_cantidad = QLabel("Cantidad de valores a generar:")
        layout_cantidad.addWidget(label_cantidad)
        
        layout_slider = QHBoxLayout()
        self.slider_cantidad = QSlider(Qt.Orientation.Horizontal)
        self.slider_cantidad.setMinimum(10)
        self.slider_cantidad.setMaximum(2000)
        self.slider_cantidad.setValue(1000)
        self.slider_cantidad.valueChanged.connect(self.actualizar_label_cantidad)
        layout_slider.addWidget(self.slider_cantidad)
        
        self.label_valor_cantidad = QLabel("1000")
        self.label_valor_cantidad.setMinimumWidth(50)
        layout_slider.addWidget(self.label_valor_cantidad)
        
        layout_cantidad.addLayout(layout_slider)
        layout.addWidget(grupo_cantidad)
        
        # Parámetros de la distribución
        self.contenedor_parametros = QFrame()
        self.layout_parametros = QVBoxLayout(self.contenedor_parametros)
        layout.addWidget(self.contenedor_parametros)
        
        return contenedor
        
    def actualizar_parametros_distribucion(self):
        """Actualiza los campos de parámetros según la distribución seleccionada"""
        # Limpiar parámetros anteriores
        while self.layout_parametros.count():
            child = self.layout_parametros.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        
        if not self.distribucion_seleccionada:
            return
            
        label_titulo = QLabel(f"Parámetros de la distribución {self.distribucion_seleccionada.capitalize()}")
        label_titulo.setObjectName("subtituloSeccion")
        self.layout_parametros.addWidget(label_titulo)
        
        # Crear campos según la distribución
        if self.distribucion_seleccionada == "binomial":
            self.crear_parametros_binomial()
        elif self.distribucion_seleccionada == "poisson":
            self.crear_parametros_poisson()
        elif self.distribucion_seleccionada == "exponencial":
            self.crear_parametros_exponencial()
        elif self.distribucion_seleccionada == "normal":
            self.crear_parametros_normal()
            
    def crear_parametros_binomial(self):
        """Crea los campos para parámetros de Binomial"""
        layout_params = QGridLayout()
        
        # Parámetro n
        layout_params.addWidget(QLabel("n (número de ensayos):"), 0, 0)
        self.input_n = QSpinBox()
        self.input_n.setMinimum(1)
        self.input_n.setMaximum(10000)
        self.input_n.setValue(10)
        layout_params.addWidget(self.input_n, 0, 1)
        
        # Parámetro p
        layout_params.addWidget(QLabel("p (probabilidad de éxito):"), 1, 0)
        self.input_p = QDoubleSpinBox()
        self.input_p.setMinimum(0.0)
        self.input_p.setMaximum(1.0)
        self.input_p.setSingleStep(0.01)
        self.input_p.setDecimals(4)
        self.input_p.setValue(0.5)
        layout_params.addWidget(self.input_p, 1, 1)
        
        self.layout_parametros.addLayout(layout_params)
        
    def crear_parametros_poisson(self):
        """Crea los campos para parámetros de Poisson"""
        layout_params = QGridLayout()
        
        # Parámetro lambda
        layout_params.addWidget(QLabel("λ (lambda - tasa):"), 0, 0)
        self.input_lambda = QDoubleSpinBox()
        self.input_lambda.setMinimum(0.01)
        self.input_lambda.setMaximum(1000.0)
        self.input_lambda.setSingleStep(0.1)
        self.input_lambda.setDecimals(2)
        self.input_lambda.setValue(5.0)
        layout_params.addWidget(self.input_lambda, 0, 1)
        
        self.layout_parametros.addLayout(layout_params)
        
    def crear_parametros_exponencial(self):
        """Crea los campos para parámetros de Exponencial"""
        layout_params = QGridLayout()
        
        # Parámetro lambda
        layout_params.addWidget(QLabel("λ (lambda - tasa):"), 0, 0)
        self.input_lambda_exp = QDoubleSpinBox()
        self.input_lambda_exp.setMinimum(0.01)
        self.input_lambda_exp.setMaximum(1000.0)
        self.input_lambda_exp.setSingleStep(0.1)
        self.input_lambda_exp.setDecimals(2)
        self.input_lambda_exp.setValue(1.0)
        layout_params.addWidget(self.input_lambda_exp, 0, 1)
        
        self.layout_parametros.addLayout(layout_params)
        
    def crear_parametros_normal(self):
        """Crea los campos para parámetros de Normal"""
        layout_params = QGridLayout()
        
        # Parámetro mu
        layout_params.addWidget(QLabel("μ (mu - media):"), 0, 0)
        self.input_mu = QDoubleSpinBox()
        self.input_mu.setMinimum(-10000.0)
        self.input_mu.setMaximum(10000.0)
        self.input_mu.setSingleStep(0.1)
        self.input_mu.setDecimals(2)
        self.input_mu.setValue(0.0)
        layout_params.addWidget(self.input_mu, 0, 1)
        
        # Parámetro sigma
        layout_params.addWidget(QLabel("σ (sigma - desviación estándar):"), 1, 0)
        self.input_sigma = QDoubleSpinBox()
        self.input_sigma.setMinimum(0.01)
        self.input_sigma.setMaximum(10000.0)
        self.input_sigma.setSingleStep(0.1)
        self.input_sigma.setDecimals(2)
        self.input_sigma.setValue(1.0)
        layout_params.addWidget(self.input_sigma, 1, 1)
        
        self.layout_parametros.addLayout(layout_params)
        
    def toggle_semilla_manual(self, checked):
        """Activa/desactiva el campo de semilla manual"""
        self.input_semilla.setEnabled(checked)
        
    def actualizar_label_cantidad(self, valor):
        """Actualiza el label con el valor del slider"""
        self.label_valor_cantidad.setText(str(valor))
        
    def crear_seccion_resultados(self):
        """Crea la sección de visualización de resultados"""
        contenedor = QFrame()
        contenedor.setObjectName("contenedorResultados")
        layout = QVBoxLayout(contenedor)
        
        # Tabs para diferentes vistas
        self.tabs_resultados = QTabWidget()
        
        # Tab 1: Histograma
        self.tab_histograma = QWidget()
        layout_histograma = QVBoxLayout(self.tab_histograma)
        self.graficador_histograma = GraficadorHistograma(modo_oscuro=False)
        layout_histograma.addWidget(self.graficador_histograma)
        self.tabs_resultados.addTab(self.tab_histograma, "📊 Histograma")
        
        # Tab 2: Estadísticas
        self.tab_estadisticas = QWidget()
        layout_stats = QVBoxLayout(self.tab_estadisticas)
        self.label_estadisticas = QLabel("Genera datos para ver estadísticas")
        self.label_estadisticas.setWordWrap(True)
        layout_stats.addWidget(self.label_estadisticas)
        self.tabs_resultados.addTab(self.tab_estadisticas, "📈 Estadísticas")
        
        # Tab 3: Tabla de datos
        self.tab_tabla = QWidget()
        layout_tabla = QVBoxLayout(self.tab_tabla)
        self.tabla_datos = QTableWidget()
        self.tabla_datos.setColumnCount(1)
        self.tabla_datos.setHorizontalHeaderLabels(["Valor"])
        layout_tabla.addWidget(self.tabla_datos)
        self.tabs_resultados.addTab(self.tab_tabla, "📋 Datos (primeros 100)")
        
        layout.addWidget(self.tabs_resultados)
        
        return contenedor
        
    def crear_botones_accion(self):
        """Crea los botones de acción"""
        contenedor = QFrame()
        layout = QHBoxLayout(contenedor)
        
        self.boton_generar = QPushButton("🎲 Generar Variables")
        self.boton_generar.setObjectName("botonPrimario")
        self.boton_generar.clicked.connect(self.generar_variables)
        layout.addWidget(self.boton_generar)
        
        self.boton_exportar = QPushButton("💾 Exportar Datos")
        self.boton_exportar.setObjectName("botonSecundario")
        self.boton_exportar.setEnabled(False)
        self.boton_exportar.clicked.connect(self.exportar_datos)
        layout.addWidget(self.boton_exportar)
        
        self.boton_siguiente = QPushButton("➡️ Pasar a Análisis")
        self.boton_siguiente.setObjectName("botonExito")
        self.boton_siguiente.setEnabled(False)
        self.boton_siguiente.clicked.connect(self.pasar_a_analisis)
        layout.addWidget(self.boton_siguiente)
        
        self.boton_limpiar = QPushButton("🗑️ Limpiar")
        self.boton_limpiar.setObjectName("botonAdvertencia")
        self.boton_limpiar.clicked.connect(self.limpiar_resultados)
        layout.addWidget(self.boton_limpiar)
        
        return contenedor
        
    def generar_variables(self):
        """Genera las variables aleatorias"""
        try:
            if not self.distribucion_seleccionada:
                QMessageBox.warning(self, "Advertencia", 
                                   "Por favor seleccione una distribución")
                return
            
            # Obtener o generar semilla
            if self.check_semilla_manual.isChecked():
                try:
                    semilla = int(self.input_semilla.text())
                except ValueError:
                    QMessageBox.warning(self, "Error", 
                                       "La semilla debe ser un número entero")
                    return
                self.generador = GeneradorLCG(semilla)
            else:
                self.generador = GeneradorLCG()
            
            # Obtener cantidad
            cantidad = self.slider_cantidad.value()
            
            # Generar según la distribución
            if self.distribucion_seleccionada == "binomial":
                n = self.input_n.value()
                p = self.input_p.value()
                dist = DistribucionBinomial(self.generador, n, p)
                self.datos_actuales = dist.generar(cantidad)
                self.parametros_actuales = {"n": n, "p": p}
                
            elif self.distribucion_seleccionada == "poisson":
                lambd = self.input_lambda.value()
                dist = DistribucionPoisson(self.generador, lambd)
                self.datos_actuales = dist.generar(cantidad)
                self.parametros_actuales = {"lambda": lambd}
                
            elif self.distribucion_seleccionada == "exponencial":
                lambd = self.input_lambda_exp.value()
                dist = DistribucionExponencial(self.generador, lambd)
                self.datos_actuales = dist.generar(cantidad)
                self.parametros_actuales = {"lambda": lambd}
                
            elif self.distribucion_seleccionada == "normal":
                mu = self.input_mu.value()
                sigma = self.input_sigma.value()
                dist = DistribucionNormal(self.generador, mu, sigma)
                self.datos_actuales = dist.generar(cantidad)
                self.parametros_actuales = {"mu": mu, "sigma": sigma}
            
            # Mostrar resultados
            self.mostrar_resultados()
            self.boton_exportar.setEnabled(True)
            self.boton_siguiente.setEnabled(True)
            
            QMessageBox.information(self, "Éxito", 
                                   f"Se generaron {cantidad} valores correctamente")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", 
                                f"Error al generar variables:\n{str(e)}\n\n{traceback.format_exc()}")
            
    def mostrar_resultados(self):
        """Muestra los resultados generados"""
        # Calcular estadísticas
        n = len(self.datos_actuales)
        media = sum(self.datos_actuales) / n
        varianza = sum((x - media) ** 2 for x in self.datos_actuales) / n
        desviacion = varianza ** 0.5
        minimo = min(self.datos_actuales)
        maximo = max(self.datos_actuales)
        
        texto_stats = f"""
        <h3>Estadísticas Descriptivas</h3>
        <p><b>Cantidad de datos:</b> {n}</p>
        <p><b>Media:</b> {media:.4f}</p>
        <p><b>Desviación estándar:</b> {desviacion:.4f}</p>
        <p><b>Varianza:</b> {varianza:.4f}</p>
        <p><b>Mínimo:</b> {minimo:.4f}</p>
        <p><b>Máximo:</b> {maximo:.4f}</p>
        <p><b>Semilla utilizada:</b> {self.generador.obtener_semilla()}</p>
        """
        self.label_estadisticas.setText(texto_stats)
        
        # Mostrar primeros 100 en tabla
        self.tabla_datos.setRowCount(min(100, n))
        for i in range(min(100, n)):
            item = QTableWidgetItem(f"{self.datos_actuales[i]:.6f}")
            self.tabla_datos.setItem(i, 0, item)
        
        # Graficar histograma
        self.graficador_histograma.graficar(
            self.datos_actuales,
            self.distribucion_seleccionada,
            self.parametros_actuales,
            bins='auto',
            titulo=f"Histograma - Distribución {self.distribucion_seleccionada.capitalize()}"
        )
            
    def exportar_datos(self):
        """Exporta los datos a un archivo"""
        if not self.datos_actuales:
            QMessageBox.warning(self, "Advertencia", 
                               "No hay datos para exportar")
            return
        
        # Elegir tipo de archivo
        opciones = QFileDialog.Option.DontUseNativeDialog
        filtros = "Archivos de texto (*.txt);;Archivos CSV (*.csv)"
        
        nombre_archivo, filtro_seleccionado = QFileDialog.getSaveFileName(
            self, "Guardar datos", "", filtros, options=opciones
        )
        
        if nombre_archivo:
            try:
                extension = ".csv" if "CSV" in filtro_seleccionado else ".txt"
                if not nombre_archivo.endswith(extension):
                    nombre_archivo += extension
                
                with open(nombre_archivo, 'w') as archivo:
                    # Escribir encabezado
                    archivo.write(f"# Distribución: {self.distribucion_seleccionada}\n")
                    archivo.write(f"# Parámetros: {self.parametros_actuales}\n")
                    archivo.write(f"# Semilla: {self.generador.obtener_semilla()}\n")
                    archivo.write(f"# Cantidad: {len(self.datos_actuales)}\n")
                    archivo.write("#" + "="*50 + "\n")
                    
                    # Escribir datos
                    for dato in self.datos_actuales:
                        archivo.write(f"{dato}\n")
                
                QMessageBox.information(self, "Éxito", 
                                       f"Datos exportados correctamente a:\n{nombre_archivo}")
            except Exception as e:
                QMessageBox.critical(self, "Error", 
                                    f"Error al exportar datos:\n{str(e)}")
                
    def pasar_a_analisis(self):
        """Emite señal para pasar a la pestaña de análisis"""
        if self.datos_actuales:
            self.datos_generados.emit(
                self.datos_actuales,
                self.distribucion_seleccionada,
                self.parametros_actuales
            )
            QMessageBox.information(self, "Datos listos", 
                                   "Los datos han sido transferidos a la pestaña de Análisis")
        
    def limpiar_resultados(self):
        """Limpia los resultados y reinicia"""
        self.datos_actuales = []
        self.parametros_actuales = {}
        self.generador = None
        self.tabla_datos.setRowCount(0)
        self.label_estadisticas.setText("Genera datos para ver estadísticas")
        self.boton_exportar.setEnabled(False)
        self.boton_siguiente.setEnabled(False)
        
        # Deseleccionar distribuciones
        for tarjeta in [self.tarjeta_binomial, self.tarjeta_poisson, 
                       self.tarjeta_exponencial, self.tarjeta_normal]:
            tarjeta.setProperty("seleccionada", False)
            tarjeta.style().unpolish(tarjeta)
            tarjeta.style().polish(tarjeta)
        
        self.distribucion_seleccionada = None
        
        # Limpiar parámetros
        while self.layout_parametros.count():
            child = self.layout_parametros.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
    
    def cambiar_tema(self, modo_oscuro):
        """Cambia el tema del graficador de histograma"""
        if hasattr(self, 'graficador_histograma'):
            self.graficador_histograma.cambiar_tema(modo_oscuro)
            # Redibujar si hay datos
            if self.datos_actuales and self.distribucion_seleccionada:
                try:
                    self.graficador_histograma.graficar(
                        self.datos_actuales,
                        self.distribucion_seleccionada,
                        self.parametros_actuales,
                        bins='auto',
                        titulo=f"Histograma - Distribución {self.distribucion_seleccionada.capitalize()}"
                    )
                except:
                    pass  # Ignorar errores al redibujar
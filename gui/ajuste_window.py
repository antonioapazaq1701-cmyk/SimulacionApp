"""
Módulo de análisis y pruebas de ajuste de distribuciones
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QLineEdit, QFrame, QTableWidget, 
                             QTableWidgetItem, QFileDialog, QMessageBox, 
                             QTabWidget, QSpinBox, QDoubleSpinBox, QGridLayout,
                             QComboBox, QCheckBox, QTextEdit, QGroupBox, QScrollArea)
from PyQt6.QtCore import Qt, pyqtSignal
import traceback
import numpy as np

from core.pruebas import PruebaChiCuadrado, PruebaKolmogorovSmirnov, PruebaShapiroWilk
from utils.file_manager import GestorArchivos
from utils.plotter import GraficadorQQ, GraficadorComparacion


class VentanaAnalisisAjuste(QWidget):
    """Ventana para análisis y pruebas de bondad de ajuste"""
    
    # Señal para notificar que se completó el análisis
    analisis_completado = pyqtSignal(dict)
    
    def __init__(self, datos_previos=None):
        super().__init__()
        self.datos_actuales = datos_previos if datos_previos else []
        self.tipo_distribucion = None
        self.parametros = {}
        self.resultados_pruebas = {}
        self.modo_oscuro = False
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
        titulo = QLabel("Análisis y Pruebas de Bondad de Ajuste")
        titulo.setObjectName("tituloSeccion")
        layout_contenido.addWidget(titulo)
        
        # Sección de carga de datos
        layout_contenido.addWidget(self.crear_seccion_carga_datos())
        
        # Sección de configuración de pruebas
        self.seccion_configuracion = self.crear_seccion_configuracion()
        layout_contenido.addWidget(self.seccion_configuracion)
        
        # Sección de resultados
        self.seccion_resultados = self.crear_seccion_resultados()
        layout_contenido.addWidget(self.seccion_resultados)
        
        # Botones de acción
        layout_contenido.addWidget(self.crear_botones_accion())
        
        # Agregar stretch al final
        layout_contenido.addStretch()
        
        # Configurar scroll
        scroll_area.setWidget(contenedor_scroll)
        layout_principal.addWidget(scroll_area)
        
    def crear_seccion_carga_datos(self):
        """Crea la sección de carga de datos"""
        contenedor = QFrame()
        contenedor.setObjectName("contenedorConfiguracion")
        layout = QVBoxLayout(contenedor)
        
        label_titulo = QLabel("Origen de los Datos")
        label_titulo.setObjectName("subtituloSeccion")
        layout.addWidget(label_titulo)
        
        # Botones de carga
        layout_botones = QHBoxLayout()
        
        self.boton_usar_previos = QPushButton("📊 Usar datos de pestaña anterior")
        self.boton_usar_previos.setObjectName("botonSecundario")
        self.boton_usar_previos.clicked.connect(self.usar_datos_previos)
        self.boton_usar_previos.setEnabled(len(self.datos_actuales) > 0)
        layout_botones.addWidget(self.boton_usar_previos)
        
        self.boton_cargar_archivo = QPushButton("📁 Cargar desde archivo")
        self.boton_cargar_archivo.setObjectName("botonPrimario")
        self.boton_cargar_archivo.clicked.connect(self.cargar_archivo)
        layout_botones.addWidget(self.boton_cargar_archivo)
        
        layout.addLayout(layout_botones)
        
        # Opciones de configuración de lectura
        grupo_config = QGroupBox("Configuración de lectura de archivo")
        layout_config = QGridLayout()
        
        layout_config.addWidget(QLabel("Líneas a omitir:"), 0, 0)
        self.spin_lineas_omitir = QSpinBox()
        self.spin_lineas_omitir.setMinimum(0)
        self.spin_lineas_omitir.setMaximum(1000)
        self.spin_lineas_omitir.setValue(0)
        layout_config.addWidget(self.spin_lineas_omitir, 0, 1)
        
        layout_config.addWidget(QLabel("Separador:"), 1, 0)
        self.combo_separador = QComboBox()
        self.combo_separador.addItems([
            "Autodetección",
            "Coma (,)",
            "Punto y coma (;)",
            "Espacio",
            "Tabulación"
        ])
        layout_config.addWidget(self.combo_separador, 1, 1)
        
        self.check_ignorar_errores = QCheckBox("Ignorar valores no numéricos")
        layout_config.addWidget(self.check_ignorar_errores, 2, 0, 1, 2)
        
        grupo_config.setLayout(layout_config)
        layout.addWidget(grupo_config)
        
        # Preview de datos
        grupo_preview = QGroupBox("Vista previa de datos")
        layout_preview = QVBoxLayout()
        
        self.label_info_datos = QLabel("No hay datos cargados")
        layout_preview.addWidget(self.label_info_datos)
        
        self.tabla_preview = QTableWidget()
        self.tabla_preview.setMinimumHeight(250)  # Aumentado de 150 a 250
        self.tabla_preview.setColumnCount(1)
        self.tabla_preview.setHorizontalHeaderLabels(["Primeros 20 valores"])
        # Ajustar ancho de columna automáticamente
        self.tabla_preview.horizontalHeader().setStretchLastSection(True)
        layout_preview.addWidget(self.tabla_preview)
        
        grupo_preview.setLayout(layout_preview)
        layout.addWidget(grupo_preview)
        
        return contenedor
        
    def crear_seccion_configuracion(self):
        """Crea la sección de configuración de pruebas"""
        contenedor = QFrame()
        contenedor.setObjectName("contenedorConfiguracion")
        layout = QVBoxLayout(contenedor)
        
        label_titulo = QLabel("Configuración de la Prueba")
        label_titulo.setObjectName("subtituloSeccion")
        layout.addWidget(label_titulo)
        
        # Selección de distribución
        layout_dist = QHBoxLayout()
        layout_dist.addWidget(QLabel("Distribución a probar:"))
        
        self.combo_distribucion = QComboBox()
        self.combo_distribucion.addItems([
            "Seleccionar...",
            "Binomial",
            "Poisson",
            "Exponencial",
            "Normal"
        ])
        self.combo_distribucion.currentTextChanged.connect(self.cambiar_distribucion)
        layout_dist.addWidget(self.combo_distribucion)
        layout_dist.addStretch()
        
        layout.addLayout(layout_dist)
        
        # Parámetros de la distribución
        self.contenedor_parametros = QFrame()
        self.layout_parametros = QVBoxLayout(self.contenedor_parametros)
        layout.addWidget(self.contenedor_parametros)
        
        # Nivel de significancia
        layout_alpha = QHBoxLayout()
        layout_alpha.addWidget(QLabel("Nivel de significancia (α):"))
        
        self.spin_alpha = QDoubleSpinBox()
        self.spin_alpha.setMinimum(0.001)
        self.spin_alpha.setMaximum(0.5)
        self.spin_alpha.setSingleStep(0.01)
        self.spin_alpha.setDecimals(3)
        self.spin_alpha.setValue(0.05)
        layout_alpha.addWidget(self.spin_alpha)
        layout_alpha.addStretch()
        
        layout.addLayout(layout_alpha)
        
        # Selección de pruebas
        grupo_pruebas = QGroupBox("Pruebas a realizar")
        layout_pruebas = QVBoxLayout()
        
        self.check_chi_cuadrado = QCheckBox("Chi-cuadrado")
        self.check_chi_cuadrado.setChecked(True)
        layout_pruebas.addWidget(self.check_chi_cuadrado)
        
        self.check_kolmogorov = QCheckBox("Kolmogorov-Smirnov (solo continuas)")
        layout_pruebas.addWidget(self.check_kolmogorov)
        
        self.check_shapiro = QCheckBox("Shapiro-Wilk (solo para Normal)")
        layout_pruebas.addWidget(self.check_shapiro)
        
        grupo_pruebas.setLayout(layout_pruebas)
        layout.addWidget(grupo_pruebas)
        
        return contenedor
        
    def crear_seccion_resultados(self):
        """Crea la sección de resultados"""
        contenedor = QFrame()
        contenedor.setObjectName("contenedorResultados")
        contenedor.setMinimumHeight(600)  # Altura mínima para mejor visualización
        layout = QVBoxLayout(contenedor)
        
        self.tabs_resultados = QTabWidget()
        
        # Tab 1: Resultados numéricos
        self.tab_resultados_numericos = QWidget()
        layout_numericos = QVBoxLayout(self.tab_resultados_numericos)
        self.text_resultados = QTextEdit()
        self.text_resultados.setReadOnly(True)
        self.text_resultados.setPlaceholderText("Los resultados aparecerán aquí...")
        self.text_resultados.setMinimumHeight(400)  # Altura mínima
        layout_numericos.addWidget(self.text_resultados)
        self.tabs_resultados.addTab(self.tab_resultados_numericos, "📋 Resultados")
        
        # Tab 2: Tabla de frecuencias
        self.tab_frecuencias = QWidget()
        layout_frecuencias = QVBoxLayout(self.tab_frecuencias)
        self.tabla_frecuencias = QTableWidget()
        self.tabla_frecuencias.setColumnCount(3)
        self.tabla_frecuencias.setHorizontalHeaderLabels([
            "Intervalo/Valor", "Frec. Observada", "Frec. Esperada"
        ])
        self.tabla_frecuencias.setMinimumHeight(400)  # Altura mínima
        # Ajustar columnas automáticamente
        self.tabla_frecuencias.horizontalHeader().setStretchLastSection(True)
        layout_frecuencias.addWidget(self.tabla_frecuencias)
        self.tabs_resultados.addTab(self.tab_frecuencias, "📊 Frecuencias")
        
        # Tab 3: Gráfico Q-Q
        self.tab_qq = QWidget()
        layout_qq = QVBoxLayout(self.tab_qq)
        layout_qq.setContentsMargins(5, 5, 5, 5)  # Márgenes pequeños
        self.graficador_qq = GraficadorQQ(modo_oscuro=self.modo_oscuro)
        self.graficador_qq.setMinimumHeight(500)  # Altura mínima del gráfico
        layout_qq.addWidget(self.graficador_qq)
        self.tabs_resultados.addTab(self.tab_qq, "📈 Gráfico Q-Q")
        
        # Tab 4: Comparación de distribuciones
        self.tab_comparacion = QWidget()
        layout_comparacion = QVBoxLayout(self.tab_comparacion)
        layout_comparacion.setContentsMargins(5, 5, 5, 5)  # Márgenes pequeños
        self.graficador_comparacion = GraficadorComparacion(modo_oscuro=self.modo_oscuro)
        self.graficador_comparacion.setMinimumHeight(500)  # Altura mínima del gráfico
        layout_comparacion.addWidget(self.graficador_comparacion)
        self.tabs_resultados.addTab(self.tab_comparacion, "📉 Comparación CDF")
        
        layout.addWidget(self.tabs_resultados)
        
        return contenedor
        
    def crear_botones_accion(self):
        """Crea los botones de acción"""
        contenedor = QFrame()
        layout = QHBoxLayout(contenedor)
        
        self.boton_realizar_prueba = QPushButton("🔬 Realizar Pruebas")
        self.boton_realizar_prueba.setObjectName("botonPrimario")
        self.boton_realizar_prueba.clicked.connect(self.realizar_pruebas)
        layout.addWidget(self.boton_realizar_prueba)
        
        self.boton_exportar = QPushButton("💾 Exportar Resultados")
        self.boton_exportar.setObjectName("botonSecundario")
        self.boton_exportar.setEnabled(False)
        self.boton_exportar.clicked.connect(self.exportar_resultados)
        layout.addWidget(self.boton_exportar)
        
        self.boton_siguiente = QPushButton("➡️ Pasar a Monte Carlo")
        self.boton_siguiente.setObjectName("botonExito")
        self.boton_siguiente.setEnabled(False)
        self.boton_siguiente.clicked.connect(self.pasar_a_montecarlo)
        layout.addWidget(self.boton_siguiente)
        
        self.boton_limpiar = QPushButton("🗑️ Limpiar")
        self.boton_limpiar.setObjectName("botonAdvertencia")
        self.boton_limpiar.clicked.connect(self.limpiar_resultados)
        layout.addWidget(self.boton_limpiar)
        
        return contenedor
        
    def usar_datos_previos(self):
        """Usa los datos de la pestaña anterior"""
        if len(self.datos_actuales) > 0:
            self.actualizar_preview_datos()
            QMessageBox.information(self, "Datos cargados", 
                                   f"Se cargaron {len(self.datos_actuales)} valores de la pestaña anterior")
        else:
            QMessageBox.warning(self, "Sin datos", 
                               "No hay datos disponibles de la pestaña anterior")
            
    def cargar_archivo(self):
        """Carga datos desde un archivo"""
        opciones = QFileDialog.Option.DontUseNativeDialog
        filtros = "Todos los archivos (*.txt *.csv);;Archivos de texto (*.txt);;Archivos CSV (*.csv)"
        
        nombre_archivo, _ = QFileDialog.getOpenFileName(
            self, "Cargar datos", "", filtros, options=opciones
        )
        
        if nombre_archivo:
            try:
                # Obtener configuración
                lineas_omitir = self.spin_lineas_omitir.value()
                
                separador_texto = self.combo_separador.currentText()
                if separador_texto == "Autodetección":
                    separador = None
                elif separador_texto == "Coma (,)":
                    separador = 'coma'
                elif separador_texto == "Punto y coma (;)":
                    separador = 'punto_coma'
                elif separador_texto == "Espacio":
                    separador = 'espacio'
                else:  # Tabulación
                    separador = 'tabulacion'
                
                ignorar_errores = self.check_ignorar_errores.isChecked()
                
                # Leer archivo
                datos, errores, lineas_error = GestorArchivos.leer_archivo(
                    nombre_archivo, lineas_omitir, separador, ignorar_errores
                )
                
                if errores and not ignorar_errores:
                    # Mostrar diálogo de error
                    respuesta = QMessageBox.question(
                        self,
                        "Errores encontrados",
                        f"Se encontraron {len(errores)} errores en el archivo.\n"
                        f"Líneas con error: {lineas_error[:10]}...\n\n"
                        f"¿Desea ignorar estos valores y continuar?",
                        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
                    )
                    
                    if respuesta == QMessageBox.StandardButton.Yes:
                        # Reintentar con ignorar_errores = True
                        datos, _, _ = GestorArchivos.leer_archivo(
                            nombre_archivo, lineas_omitir, separador, True
                        )
                    else:
                        return
                
                if len(datos) == 0:
                    QMessageBox.warning(self, "Sin datos", 
                                       "No se encontraron datos válidos en el archivo")
                    return
                
                self.datos_actuales = datos
                self.actualizar_preview_datos()
                
                mensaje = f"Se cargaron {len(datos)} valores correctamente"
                if errores:
                    mensaje += f"\n({len(errores)} valores fueron ignorados)"
                
                QMessageBox.information(self, "Datos cargados", mensaje)
                
            except Exception as e:
                QMessageBox.critical(self, "Error", 
                                    f"Error al cargar el archivo:\n{str(e)}")
                
    def actualizar_preview_datos(self):
        """Actualiza la vista previa de datos"""
        n = len(self.datos_actuales)
        media = np.mean(self.datos_actuales)
        std = np.std(self.datos_actuales)
        
        self.label_info_datos.setText(
            f"Datos cargados: {n} valores | Media: {media:.4f} | Desv. Est.: {std:.4f}"
        )
        
        # Mostrar primeros 20 valores
        self.tabla_preview.setRowCount(min(20, n))
        for i in range(min(20, n)):
            item = QTableWidgetItem(f"{self.datos_actuales[i]:.6f}")
            self.tabla_preview.setItem(i, 0, item)
            
    def cambiar_distribucion(self, texto):
        """Maneja el cambio de distribución seleccionada"""
        # Limpiar parámetros anteriores
        while self.layout_parametros.count():
            child = self.layout_parametros.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        
        if texto == "Seleccionar...":
            self.tipo_distribucion = None
            return
        
        self.tipo_distribucion = texto.lower()
        
        # Agregar opción de estimación automática
        self.check_estimar_auto = QCheckBox("Estimar parámetros automáticamente desde los datos")
        self.check_estimar_auto.toggled.connect(self.toggle_estimacion_automatica)
        self.layout_parametros.addWidget(self.check_estimar_auto)
        
        # Crear campos de parámetros
        self.contenedor_params_manuales = QFrame()
        layout_params = QGridLayout(self.contenedor_params_manuales)
        
        if self.tipo_distribucion == "binomial":
            layout_params.addWidget(QLabel("n (ensayos):"), 0, 0)
            self.input_n = QSpinBox()
            self.input_n.setMinimum(1)
            self.input_n.setMaximum(10000)
            self.input_n.setValue(10)
            layout_params.addWidget(self.input_n, 0, 1)
            
            layout_params.addWidget(QLabel("p (probabilidad):"), 1, 0)
            self.input_p = QDoubleSpinBox()
            self.input_p.setMinimum(0.0)
            self.input_p.setMaximum(1.0)
            self.input_p.setSingleStep(0.01)
            self.input_p.setDecimals(4)
            self.input_p.setValue(0.5)
            layout_params.addWidget(self.input_p, 1, 1)
            
        elif self.tipo_distribucion == "poisson":
            layout_params.addWidget(QLabel("λ (lambda):"), 0, 0)
            self.input_lambda = QDoubleSpinBox()
            self.input_lambda.setMinimum(0.01)
            self.input_lambda.setMaximum(1000.0)
            self.input_lambda.setSingleStep(0.1)
            self.input_lambda.setDecimals(2)
            self.input_lambda.setValue(5.0)
            layout_params.addWidget(self.input_lambda, 0, 1)
            
        elif self.tipo_distribucion == "exponencial":
            layout_params.addWidget(QLabel("λ (lambda):"), 0, 0)
            self.input_lambda_exp = QDoubleSpinBox()
            self.input_lambda_exp.setMinimum(0.01)
            self.input_lambda_exp.setMaximum(1000.0)
            self.input_lambda_exp.setSingleStep(0.1)
            self.input_lambda_exp.setDecimals(2)
            self.input_lambda_exp.setValue(1.0)
            layout_params.addWidget(self.input_lambda_exp, 0, 1)
            
        elif self.tipo_distribucion == "normal":
            layout_params.addWidget(QLabel("μ (mu - media):"), 0, 0)
            self.input_mu = QDoubleSpinBox()
            self.input_mu.setMinimum(-10000.0)
            self.input_mu.setMaximum(10000.0)
            self.input_mu.setSingleStep(0.1)
            self.input_mu.setDecimals(2)
            self.input_mu.setValue(0.0)
            layout_params.addWidget(self.input_mu, 0, 1)
            
            layout_params.addWidget(QLabel("σ (sigma - desv. est.):"), 1, 0)
            self.input_sigma = QDoubleSpinBox()
            self.input_sigma.setMinimum(0.01)
            self.input_sigma.setMaximum(10000.0)
            self.input_sigma.setSingleStep(0.1)
            self.input_sigma.setDecimals(2)
            self.input_sigma.setValue(1.0)
            layout_params.addWidget(self.input_sigma, 1, 1)
        
        self.layout_parametros.addWidget(self.contenedor_params_manuales)
        
        # Habilitar/deshabilitar pruebas según distribución
        self.actualizar_pruebas_disponibles()
        
    def toggle_estimacion_automatica(self, checked):
        """Activa/desactiva la estimación automática de parámetros"""
        self.contenedor_params_manuales.setEnabled(not checked)
        
    def actualizar_pruebas_disponibles(self):
        """Actualiza qué pruebas están disponibles según la distribución"""
        if self.tipo_distribucion in ['exponencial', 'normal']:
            self.check_kolmogorov.setEnabled(True)
        else:
            self.check_kolmogorov.setEnabled(False)
            self.check_kolmogorov.setChecked(False)
        
        if self.tipo_distribucion == 'normal':
            self.check_shapiro.setEnabled(True)
        else:
            self.check_shapiro.setEnabled(False)
            self.check_shapiro.setChecked(False)
            
    def estimar_parametros(self):
        """Estima parámetros desde los datos"""
        if len(self.datos_actuales) == 0:
            return None
            
        datos = np.array(self.datos_actuales)
        
        if self.tipo_distribucion == "binomial":
            # Estimar n y p
            media = np.mean(datos)
            varianza = np.var(datos)
            p_est = 1 - (varianza / media) if media > 0 else 0.5
            p_est = max(0.01, min(0.99, p_est))
            n_est = int(media / p_est) if p_est > 0 else 10
            return {'n': n_est, 'p': p_est}
            
        elif self.tipo_distribucion == "poisson":
            # Lambda = media
            return {'lambda': np.mean(datos)}
            
        elif self.tipo_distribucion == "exponencial":
            # Lambda = 1/media
            media = np.mean(datos)
            return {'lambda': 1/media if media > 0 else 1.0}
            
        elif self.tipo_distribucion == "normal":
            # Mu y sigma
            return {'mu': np.mean(datos), 'sigma': np.std(datos)}
        
        return None
        
    def obtener_parametros(self):
        """Obtiene los parámetros configurados o estimados"""
        if self.check_estimar_auto.isChecked():
            params = self.estimar_parametros()
            if params:
                QMessageBox.information(self, "Parámetros estimados", 
                                       f"Parámetros estimados desde los datos:\n{params}\n\n"
                                       "Nota: Los resultados pueden ser más sensibles debido a esta estimación.")
            return params
        else:
            # Obtener parámetros manuales
            if self.tipo_distribucion == "binomial":
                return {'n': self.input_n.value(), 'p': self.input_p.value()}
            elif self.tipo_distribucion == "poisson":
                return {'lambda': self.input_lambda.value()}
            elif self.tipo_distribucion == "exponencial":
                return {'lambda': self.input_lambda_exp.value()}
            elif self.tipo_distribucion == "normal":
                return {'mu': self.input_mu.value(), 'sigma': self.input_sigma.value()}
        
        return None
        
    def realizar_pruebas(self):
        """Realiza las pruebas de bondad de ajuste seleccionadas"""
        try:
            # Validaciones
            if len(self.datos_actuales) == 0:
                QMessageBox.warning(self, "Sin datos", 
                                   "Primero debe cargar datos para analizar")
                return
            
            if not self.tipo_distribucion:
                QMessageBox.warning(self, "Sin distribución", 
                                   "Debe seleccionar una distribución a probar")
                return
            
            if not (self.check_chi_cuadrado.isChecked() or 
                   self.check_kolmogorov.isChecked() or 
                   self.check_shapiro.isChecked()):
                QMessageBox.warning(self, "Sin pruebas", 
                                   "Debe seleccionar al menos una prueba")
                return
            
            # Obtener parámetros
            self.parametros = self.obtener_parametros()
            if not self.parametros:
                QMessageBox.warning(self, "Error", 
                                   "No se pudieron obtener los parámetros")
                return
            
            alpha = self.spin_alpha.value()
            self.resultados_pruebas = {}
            texto_resultados = ""
            
            # Chi-cuadrado
            if self.check_chi_cuadrado.isChecked():
                prueba_chi = PruebaChiCuadrado(
                    self.datos_actuales, self.tipo_distribucion, 
                    self.parametros, alpha
                )
                if prueba_chi.ejecutar():
                    self.resultados_pruebas['chi_cuadrado'] = prueba_chi.obtener_resultados()
                    texto_resultados += "=== PRUEBA CHI-CUADRADO ===\n"
                    texto_resultados += f"{self.resultados_pruebas['chi_cuadrado']['interpretacion']}\n\n"
                    
                    # Actualizar tabla de frecuencias
                    self.actualizar_tabla_frecuencias(self.resultados_pruebas['chi_cuadrado']['tabla'])
            
            # Kolmogorov-Smirnov
            if self.check_kolmogorov.isChecked() and self.check_kolmogorov.isEnabled():
                prueba_ks = PruebaKolmogorovSmirnov(
                    self.datos_actuales, self.tipo_distribucion,
                    self.parametros, alpha
                )
                if prueba_ks.ejecutar():
                    self.resultados_pruebas['kolmogorov'] = prueba_ks.obtener_resultados()
                    texto_resultados += "=== PRUEBA KOLMOGOROV-SMIRNOV ===\n"
                    texto_resultados += f"{self.resultados_pruebas['kolmogorov']['interpretacion']}\n\n"
            
            # Shapiro-Wilk
            if self.check_shapiro.isChecked() and self.check_shapiro.isEnabled():
                prueba_sw = PruebaShapiroWilk(self.datos_actuales, alpha)
                if prueba_sw.ejecutar():
                    self.resultados_pruebas['shapiro'] = prueba_sw.obtener_resultados()
                    texto_resultados += "=== PRUEBA SHAPIRO-WILK ===\n"
                    texto_resultados += f"{self.resultados_pruebas['shapiro']['interpretacion']}\n\n"
            
            # Mostrar resultados
            self.text_resultados.setText(texto_resultados)
            
            # Generar gráficos
            self.graficador_qq.graficar(
                self.datos_actuales, self.tipo_distribucion, self.parametros,
                f"Gráfico Q-Q - {self.tipo_distribucion.capitalize()}"
            )
            
            self.graficador_comparacion.graficar(
                self.datos_actuales, self.tipo_distribucion, self.parametros,
                f"Comparación de Distribuciones - {self.tipo_distribucion.capitalize()}"
            )
            
            self.boton_exportar.setEnabled(True)
            self.boton_siguiente.setEnabled(True)
            
            QMessageBox.information(self, "Pruebas completadas", 
                                   "Las pruebas se ejecutaron correctamente")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", 
                                f"Error al realizar las pruebas:\n{str(e)}\n\n{traceback.format_exc()}")
            
    def actualizar_tabla_frecuencias(self, tabla_datos):
        """Actualiza la tabla de frecuencias observadas y esperadas"""
        intervalos = tabla_datos['intervalos']
        freq_obs = tabla_datos['frecuencias_observadas']
        freq_esp = tabla_datos['frecuencias_esperadas']
        
        self.tabla_frecuencias.setRowCount(len(intervalos))
        
        for i in range(len(intervalos)):
            # Intervalo
            item_intervalo = QTableWidgetItem(str(intervalos[i]))
            self.tabla_frecuencias.setItem(i, 0, item_intervalo)
            
            # Frecuencia observada
            item_obs = QTableWidgetItem(f"{freq_obs[i]:.2f}")
            self.tabla_frecuencias.setItem(i, 1, item_obs)
            
            # Frecuencia esperada
            item_esp = QTableWidgetItem(f"{freq_esp[i]:.2f}")
            self.tabla_frecuencias.setItem(i, 2, item_esp)
    
    def exportar_resultados(self):
        """Exporta los resultados de las pruebas"""
        if not self.resultados_pruebas:
            QMessageBox.warning(self, "Sin resultados", 
                               "No hay resultados para exportar")
            return
        
        opciones = QFileDialog.Option.DontUseNativeDialog
        filtros = "Archivos de texto (*.txt);;Archivos CSV (*.csv)"
        
        nombre_archivo, filtro = QFileDialog.getSaveFileName(
            self, "Exportar resultados", "", filtros, options=opciones
        )
        
        if nombre_archivo:
            try:
                extension = ".csv" if "CSV" in filtro else ".txt"
                if not nombre_archivo.endswith(extension):
                    nombre_archivo += extension
                
                with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
                    archivo.write("=" * 70 + "\n")
                    archivo.write("RESULTADOS DE PRUEBAS DE BONDAD DE AJUSTE\n")
                    archivo.write("=" * 70 + "\n\n")
                    
                    archivo.write(f"Distribución probada: {self.tipo_distribucion}\n")
                    archivo.write(f"Parámetros: {self.parametros}\n")
                    archivo.write(f"Nivel de significancia: {self.spin_alpha.value()}\n")
                    archivo.write(f"Cantidad de datos: {len(self.datos_actuales)}\n\n")
                    
                    # Resultados de cada prueba
                    for nombre_prueba, resultados in self.resultados_pruebas.items():
                        archivo.write(f"\n{'=' * 70}\n")
                        archivo.write(f"PRUEBA: {nombre_prueba.upper().replace('_', ' ')}\n")
                        archivo.write(f"{'=' * 70}\n\n")
                        archivo.write(f"{resultados['interpretacion']}\n\n")
                        
                        if 'tabla' in resultados:
                            archivo.write("\nTabla de Frecuencias:\n")
                            archivo.write("-" * 60 + "\n")
                            archivo.write(f"{'Intervalo':<20} {'Obs.':<15} {'Esp.':<15}\n")
                            archivo.write("-" * 60 + "\n")
                            
                            tabla = resultados['tabla']
                            for i in range(len(tabla['intervalos'])):
                                archivo.write(
                                    f"{tabla['intervalos'][i]:<20} "
                                    f"{tabla['frecuencias_observadas'][i]:<15.2f} "
                                    f"{tabla['frecuencias_esperadas'][i]:<15.2f}\n"
                                )
                            archivo.write("-" * 60 + "\n")
                
                QMessageBox.information(self, "Exportación exitosa", 
                                       f"Resultados exportados a:\n{nombre_archivo}")
                
            except Exception as e:
                QMessageBox.critical(self, "Error", 
                                    f"Error al exportar resultados:\n{str(e)}")
    
    def pasar_a_montecarlo(self):
        """Emite señal para pasar a la pestaña Monte Carlo"""
        info = {
            'datos': self.datos_actuales,
            'distribucion': self.tipo_distribucion,
            'parametros': self.parametros,
            'resultados_pruebas': self.resultados_pruebas
        }
        self.analisis_completado.emit(info)
        QMessageBox.information(self, "Análisis completado", 
                               "Los resultados están listos para simulación Monte Carlo")
    
    def limpiar_resultados(self):
        """Limpia los resultados y reinicia"""
        self.datos_actuales = []
        self.tipo_distribucion = None
        self.parametros = {}
        self.resultados_pruebas = {}
        
        self.tabla_preview.setRowCount(0)
        self.label_info_datos.setText("No hay datos cargados")
        self.combo_distribucion.setCurrentIndex(0)
        self.text_resultados.clear()
        self.tabla_frecuencias.setRowCount(0)
        
        self.boton_exportar.setEnabled(False)
        self.boton_siguiente.setEnabled(False)
        self.boton_usar_previos.setEnabled(False)
    
    def actualizar_datos_previos(self, datos, tipo_dist=None, params=None):
        """Actualiza los datos disponibles desde la pestaña anterior"""
        self.datos_actuales = datos
        self.boton_usar_previos.setEnabled(len(datos) > 0)
        
        # Si vienen con información de distribución, preconfigurar
        if tipo_dist and params:
            self.tipo_distribucion = tipo_dist
            self.parametros = params
            
            # Seleccionar en combo
            index = self.combo_distribucion.findText(
                tipo_dist.capitalize(), 
                Qt.MatchFlag.MatchFixedString
            )
            if index >= 0:
                self.combo_distribucion.setCurrentIndex(index)
    
    def cambiar_tema(self, modo_oscuro):
        """Cambia el tema de los gráficos"""
        self.modo_oscuro = modo_oscuro
        self.graficador_qq.cambiar_tema(modo_oscuro)
        self.graficador_comparacion.cambiar_tema(modo_oscuro)
        
        # Redibujar si hay gráficos
        if self.tipo_distribucion and len(self.datos_actuales) > 0:
            try:
                self.graficador_qq.graficar(
                    self.datos_actuales, self.tipo_distribucion, self.parametros,
                    f"Gráfico Q-Q - {self.tipo_distribucion.capitalize()}"
                )
                self.graficador_comparacion.graficar(
                    self.datos_actuales, self.tipo_distribucion, self.parametros,
                    f"Comparación de Distribuciones - {self.tipo_distribucion.capitalize()}"
                )
            except:
                pass  # Si hay error al redibujar, ignorar
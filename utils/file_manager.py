"""
Módulo para manejo de archivos (lectura y escritura)
"""

import os
from datetime import datetime


class GestorArchivos:
    """Clase para manejar la lectura y escritura de archivos de datos"""
    
    @staticmethod
    def leer_archivo(ruta_archivo, lineas_omitir=0, separador=None, ignorar_no_numericos=False):
        """
        Lee datos numéricos desde un archivo
        
        Args:
            ruta_archivo: Ruta completa del archivo
            lineas_omitir: Número de líneas a omitir desde el inicio (encabezados/comentarios)
            separador: Tipo de separador (',', ';', ' ', '\t', None para autodetección)
            ignorar_no_numericos: Si True, ignora valores no numéricos; si False, lanza excepción
            
        Returns:
            tuple: (datos_validos, errores_encontrados, lineas_con_error)
        """
        if not os.path.exists(ruta_archivo):
            raise FileNotFoundError(f"El archivo no existe: {ruta_archivo}")
        
        datos_validos = []
        errores_encontrados = []
        lineas_con_error = []
        
        try:
            with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
                lineas = archivo.readlines()
                
                # Omitir las líneas especificadas
                lineas_procesadas = lineas[lineas_omitir:]
                
                for numero_linea, linea in enumerate(lineas_procesadas, start=lineas_omitir + 1):
                    linea = linea.strip()
                    
                    # Saltar líneas vacías
                    if not linea:
                        continue
                    
                    # Saltar líneas que comienzan con #
                    if linea.startswith('#'):
                        continue
                    
                    # Intentar procesar la línea
                    valores_en_linea = GestorArchivos._procesar_linea(
                        linea, separador, ignorar_no_numericos
                    )
                    
                    if valores_en_linea['exito']:
                        datos_validos.extend(valores_en_linea['datos'])
                    else:
                        errores_encontrados.append(valores_en_linea['error'])
                        lineas_con_error.append(numero_linea)
            
            # Si hay errores y no se deben ignorar, lanzar excepción
            if errores_encontrados and not ignorar_no_numericos:
                mensaje_error = f"Se encontraron {len(errores_encontrados)} errores en las líneas: {lineas_con_error}\n"
                mensaje_error += f"Primer error: {errores_encontrados[0]}"
                raise ValueError(mensaje_error)
            
            return datos_validos, errores_encontrados, lineas_con_error
            
        except UnicodeDecodeError:
            # Intentar con otra codificación
            try:
                with open(ruta_archivo, 'r', encoding='latin-1') as archivo:
                    lineas = archivo.readlines()
                    return GestorArchivos.leer_archivo(
                        ruta_archivo, lineas_omitir, separador, ignorar_no_numericos
                    )
            except Exception as e:
                raise Exception(f"Error al leer el archivo con diferentes codificaciones: {str(e)}")
    
    @staticmethod
    def _procesar_linea(linea, separador, ignorar_no_numericos):
        """
        Procesa una línea del archivo y extrae valores numéricos
        
        Returns:
            dict: {'exito': bool, 'datos': list, 'error': str}
        """
        resultado = {
            'exito': True,
            'datos': [],
            'error': None
        }
        
        try:
            # Determinar separador si es None
            if separador is None:
                separador = GestorArchivos._detectar_separador(linea)
            
            # Dividir la línea según el separador
            if separador == 'espacio':
                partes = linea.split()
            elif separador == 'coma':
                partes = linea.split(',')
            elif separador == 'punto_coma':
                partes = linea.split(';')
            elif separador == 'tabulacion':
                partes = linea.split('\t')
            else:
                partes = [linea]  # Asumir un solo valor por línea
            
            # Convertir a números
            for parte in partes:
                parte = parte.strip()
                if not parte:
                    continue
                
                try:
                    # Intentar convertir a float
                    numero = float(parte.replace(',', '.'))  # Manejar comas decimales
                    resultado['datos'].append(numero)
                except ValueError:
                    if not ignorar_no_numericos:
                        resultado['exito'] = False
                        resultado['error'] = f"Valor no numérico encontrado: '{parte}'"
                        return resultado
                    # Si se deben ignorar, simplemente continuar
        
        except Exception as e:
            resultado['exito'] = False
            resultado['error'] = f"Error al procesar línea: {str(e)}"
        
        return resultado
    
    @staticmethod
    def _detectar_separador(linea):
        """
        Detecta automáticamente el tipo de separador en una línea
        
        Returns:
            str: Tipo de separador detectado
        """
        # Contar ocurrencias de diferentes separadores
        separadores = {
            'coma': linea.count(','),
            'punto_coma': linea.count(';'),
            'tabulacion': linea.count('\t'),
            'espacio': len(linea.split()) - 1
        }
        
        # Retornar el más común (excluyendo 0)
        separadores_validos = {k: v for k, v in separadores.items() if v > 0}
        
        if not separadores_validos:
            return None
        
        return max(separadores_validos, key=separadores_validos.get)
    
    @staticmethod
    def escribir_archivo_simple(ruta_archivo, datos, metadata=None):
        """
        Escribe datos en formato simple (un valor por línea)
        
        Args:
            ruta_archivo: Ruta completa del archivo de destino
            datos: Lista de valores numéricos
            metadata: Diccionario opcional con información adicional
        """
        try:
            with open(ruta_archivo, 'w', encoding='utf-8') as archivo:
                # Escribir metadata si existe
                if metadata:
                    archivo.write("# " + "=" * 60 + "\n")
                    archivo.write(f"# Archivo generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    
                    for clave, valor in metadata.items():
                        archivo.write(f"# {clave}: {valor}\n")
                    
                    archivo.write("# " + "=" * 60 + "\n")
                    archivo.write("#\n")
                
                # Escribir datos
                for dato in datos:
                    archivo.write(f"{dato}\n")
            
            return True
            
        except Exception as e:
            raise Exception(f"Error al escribir archivo: {str(e)}")
    
    @staticmethod
    def escribir_archivo_csv(ruta_archivo, datos, metadata=None, separador=','):
        """
        Escribe datos en formato CSV
        
        Args:
            ruta_archivo: Ruta completa del archivo de destino
            datos: Lista de valores numéricos o lista de listas para múltiples columnas
            metadata: Diccionario opcional con información adicional
            separador: Separador a usar (por defecto coma)
        """
        try:
            with open(ruta_archivo, 'w', encoding='utf-8') as archivo:
                # Escribir metadata como comentarios
                if metadata:
                    archivo.write("# " + "=" * 60 + "\n")
                    archivo.write(f"# Archivo generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    
                    for clave, valor in metadata.items():
                        archivo.write(f"# {clave}: {valor}\n")
                    
                    archivo.write("# " + "=" * 60 + "\n")
                
                # Escribir encabezado
                archivo.write(f"Valor\n")
                
                # Escribir datos
                for dato in datos:
                    if isinstance(dato, (list, tuple)):
                        archivo.write(separador.join(str(d) for d in dato) + "\n")
                    else:
                        archivo.write(f"{dato}\n")
            
            return True
            
        except Exception as e:
            raise Exception(f"Error al escribir archivo CSV: {str(e)}")
    
    @staticmethod
    def generar_nombre_archivo(prefijo="datos", extension="txt", incluir_timestamp=True):
        """
        Genera un nombre de archivo con timestamp opcional
        
        Args:
            prefijo: Prefijo del nombre del archivo
            extension: Extensión del archivo (sin punto)
            incluir_timestamp: Si True, incluye fecha y hora en el nombre
            
        Returns:
            str: Nombre de archivo generado
        """
        if incluir_timestamp:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            return f"{prefijo}_{timestamp}.{extension}"
        else:
            return f"{prefijo}.{extension}"
    
    @staticmethod
    def validar_datos_numericos(datos):
        """
        Valida que todos los datos sean numéricos
        
        Args:
            datos: Lista de valores a validar
            
        Returns:
            tuple: (es_valido, errores)
        """
        errores = []
        
        for i, dato in enumerate(datos):
            if not isinstance(dato, (int, float)):
                try:
                    float(dato)
                except (ValueError, TypeError):
                    errores.append(f"Posición {i}: '{dato}' no es un número válido")
        
        return len(errores) == 0, errores
    
    @staticmethod
    def obtener_estadisticas_archivo(ruta_archivo):
        """
        Obtiene información básica sobre un archivo
        
        Returns:
            dict: Información del archivo
        """
        if not os.path.exists(ruta_archivo):
            return None
        
        try:
            info = {
                'nombre': os.path.basename(ruta_archivo),
                'ruta_completa': os.path.abspath(ruta_archivo),
                'tamanio_bytes': os.path.getsize(ruta_archivo),
                'tamanio_kb': round(os.path.getsize(ruta_archivo) / 1024, 2),
                'fecha_modificacion': datetime.fromtimestamp(
                    os.path.getmtime(ruta_archivo)
                ).strftime('%Y-%m-%d %H:%M:%S')
            }
            
            # Contar líneas
            with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
                info['total_lineas'] = sum(1 for _ in archivo)
            
            return info
            
        except Exception as e:
            return {'error': str(e)}


class DialogoConfiguracionLectura:
    """
    Clase para almacenar la configuración de lectura de archivos
    Útil para pasar entre componentes
    """
    
    def __init__(self):
        self.lineas_omitir = 0
        self.separador = None  # None = autodetección
        self.ignorar_no_numericos = False
    
    def establecer_configuracion(self, lineas_omitir=0, separador=None, ignorar_no_numericos=False):
        """Establece la configuración de lectura"""
        self.lineas_omitir = lineas_omitir
        self.separador = separador
        self.ignorar_no_numericos = ignorar_no_numericos
    
    def obtener_configuracion(self):
        """Retorna la configuración como diccionario"""
        return {
            'lineas_omitir': self.lineas_omitir,
            'separador': self.separador,
            'ignorar_no_numericos': self.ignorar_no_numericos
        }
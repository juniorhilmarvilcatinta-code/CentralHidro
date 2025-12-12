"""
Sistema de Datos Compartidos - Singleton
Permite compartir datos entre todas las pestañas de la aplicación
"""

class DatosCompartidos:
    """Singleton para compartir datos entre pestañas"""
    _instance = None
    _observers = []
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatosCompartidos, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        self._initialized = True
        self._datos = {
            # Información del proyecto
            'proyecto': {
                'nombre': '',
                'ubicacion': '',
                'responsable': ''
            },
            
            # Datos Geográficos y Climáticos (Nuevo)
            'geo_ubicacion': {
                'latitud': 0.0,
                'longitud': 0.0,
                'direccion': ''
            },
            'clima': {
                'elevacion': 0,
                'temperatura': 0,
                'precipitacion': 0,
                'humedad': 0,
                'velocidad_viento': 0
            },
            
            # Datos de caudales
            'caudales': {
                'mensuales': [],
                'caudal_diseno': 0,
                'caudal_max': 0,
                'caudal_min': 0,
                'caudal_promedio': 0
            },
            
            # Datos hidráulicos
            'hidraulica': {
                'nivel_embalse': 0,
                'nivel_descarga': 0,
                'salto_bruto': 0,
                'salto_neto': 0,
                'perdidas_totales': 0,
                'longitud_tuberia': 0,
                'diametro_tuberia': 0,
                'velocidad_tuberia': 0,
                'caudal': 0,
                'potencia_hidraulica': 0,
                'potencia_turbina': 0,
                'potencia_electrica': 0,
                'eficiencia_turbina': 0.90,
                'eficiencia_generador': 0.96
            },
            
            # Datos de turbina
            'turbina': {
                'tipo': '',
                'numero_unidades': 1,
                'eficiencia': 0,
                'rpm': 0,
                'ns': 0,
                'diametro_rodete': 0,
                'potencia_unitaria': 0
            },
            
            # Datos económicos
            'economico': {
                'inversion_total': 0,
                'costo_por_kw': 0,
                'costos_om': 0,
                'precio_energia': 0.08,
                'vida_util': 50,
                'tasa_descuento': 0.10,
                'van': 0,
                'tir': 0,
                'payback': 0
            },
            
            # Resultados
            'resultados': {
                'energia_anual': 0,
                'factor_planta': 0,
                'horas_equivalentes': 0,
                'co2_evitado': 0,
                'ingreso_anual': 0
            },
            
            # --- SECCIONES INTEGRALES ---
            'civil_geotecnia': {},
            'civil_presa': {},
            'civil_tuberia': {},
            'electro_generador': {},
            'electro_transformador': {},
            'gestion_ambiental': {},
            'gestion_seguridad': {},
            'gestion_cronograma': {},
            'gestion_capex': {},
            
            # Estado del proyecto
            'estado': {
                'caudales_completo': False,
                'hidraulica_completo': False,
                'turbina_completo': False,
                'economico_completo': False,
                'porcentaje_completado': 0
            }
        }
    
    def set(self, seccion, clave, valor):
        """Establece un valor y notifica a los observadores"""
        if seccion in self._datos and clave in self._datos[seccion]:
            self._datos[seccion][clave] = valor
            self._actualizar_estado()
            self._notificar_observadores(seccion, clave, valor)
    
    def get(self, seccion, clave=None):
        """Obtiene un valor o toda una sección"""
        if clave is None:
            return self._datos.get(seccion, {})
        return self._datos.get(seccion, {}).get(clave, None)
    
    def set_seccion(self, seccion, datos):
        """Establece toda una sección de datos"""
        if seccion in self._datos:
            self._datos[seccion].update(datos)
            self._actualizar_estado()
            self._notificar_observadores(seccion, None, datos)
    
    def get_all(self):
        """Obtiene todos los datos"""
        return self._datos
    
    def reset(self):
        """Reinicia todos los datos"""
        self.__init__()
        self._initialized = True
    
    def agregar_observador(self, callback):
        """Agrega un observador que será notificado de cambios"""
        if callback not in self._observers:
            self._observers.append(callback)
    
    def remover_observador(self, callback):
        """Remueve un observador"""
        if callback in self._observers:
            self._observers.remove(callback)
    
    def _notificar_observadores(self, seccion, clave, valor):
        """Notifica a todos los observadores de un cambio"""
        for callback in self._observers:
            try:
                callback(seccion, clave, valor)
            except Exception as e:
                print(f"Error notificando observador: {e}")
    
    def _actualizar_estado(self):
        """Actualiza el estado de completitud del proyecto"""
        # Verificar caudales
        self._datos['estado']['caudales_completo'] = (
            len(self._datos['caudales']['mensuales']) == 12 and
            self._datos['caudales']['caudal_diseno'] > 0
        )
        
        # Verificar hidráulica
        self._datos['estado']['hidraulica_completo'] = (
            self._datos['hidraulica']['salto_neto'] > 0 and
            self._datos['hidraulica']['potencia_electrica'] > 0
        )
        
        # Verificar turbina
        self._datos['estado']['turbina_completo'] = (
            self._datos['turbina']['tipo'] != '' and
            self._datos['turbina']['eficiencia'] > 0
        )
        
        # Verificar económico
        self._datos['estado']['economico_completo'] = (
            self._datos['economico']['inversion_total'] > 0 and
            self._datos['economico']['van'] != 0
        )
        
        # Calcular porcentaje
        completados = sum([
            self._datos['estado']['caudales_completo'],
            self._datos['estado']['hidraulica_completo'],
            self._datos['estado']['turbina_completo'],
            self._datos['estado']['economico_completo']
        ])
        self._datos['estado']['porcentaje_completado'] = (completados / 4) * 100
    
    def calcular_resultados_automaticos(self):
        """Calcula resultados derivados automáticamente"""
        # Calcular energía anual
        potencia_kw = self._datos['hidraulica']['potencia_electrica']
        if potencia_kw > 0:
            # Estimar factor de planta basado en tipo de central
            factor_planta = 0.70  # Típico para hidroeléctricas
            horas_año = 8760
            energia_anual = (potencia_kw * horas_año * factor_planta) / 1000  # MWh
            
            self._datos['resultados']['energia_anual'] = energia_anual
            self._datos['resultados']['factor_planta'] = factor_planta * 100
            self._datos['resultados']['horas_equivalentes'] = horas_año * factor_planta
            
            # CO2 evitado (0.5 ton/MWh)
            self._datos['resultados']['co2_evitado'] = energia_anual * 0.5
            
            # Ingreso anual
            precio = self._datos['economico']['precio_energia']
            self._datos['resultados']['ingreso_anual'] = energia_anual * precio * 1000
    
    def validar_datos(self):
        """Valida los datos ingresados"""
        errores = []
        advertencias = []
        
        # Validar caudales
        if self._datos['caudales']['caudal_diseno'] <= 0:
            advertencias.append("Caudal de diseño no definido")
        
        # Validar hidráulica
        salto = self._datos['hidraulica']['salto_neto']
        if salto <= 0:
            advertencias.append("Salto neto no calculado")
        elif salto < 2:
            errores.append("Salto neto muy bajo (< 2m)")
        elif salto > 2000:
            errores.append("Salto neto muy alto (> 2000m)")
        
        # Validar caudal
        caudal = self._datos['hidraulica']['caudal']
        if caudal <= 0:
            advertencias.append("Caudal no definido")
        elif caudal < 0.05:
            advertencias.append("Caudal muy bajo (< 0.05 m³/s)")
        
        # Validar turbina
        if not self._datos['turbina']['tipo']:
            advertencias.append("Turbina no seleccionada")
        
        # Validar velocidad en tubería
        velocidad = self._datos['hidraulica']['velocidad_tuberia']
        if velocidad > 6:
            advertencias.append(f"Velocidad en tubería alta ({velocidad:.1f} m/s > 6 m/s)")
        
        return {
            'valido': len(errores) == 0,
            'errores': errores,
            'advertencias': advertencias
        }
    
    def obtener_resumen(self):
        """Obtiene un resumen del proyecto"""
        return {
            'nombre': self._datos['proyecto']['nombre'],
            'potencia': self._datos['hidraulica']['potencia_electrica'],
            'energia_anual': self._datos['resultados']['energia_anual'],
            'van': self._datos['economico']['van'],
            'tir': self._datos['economico']['tir'],
            'turbina': self._datos['turbina']['tipo'],
            'completado': self._datos['estado']['porcentaje_completado']
        }

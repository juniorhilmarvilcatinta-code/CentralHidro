"""
Análisis de Sensibilidad - Similar a RETScreen
Evalúa cómo varían los resultados con cambios en parámetros clave
"""
import numpy as np
from core.hidraulica_calculator import HidraulicaCalculator

class AnalisisSensibilidad:
    def __init__(self):
        self.calc_hidraulica = HidraulicaCalculator()
    
    def analizar_parametro(self, parametro_base, rango_variacion, 
                          funcion_calculo, **kwargs):
        """
        Analiza sensibilidad de un parámetro
        
        Args:
            parametro_base: Valor base del parámetro
            rango_variacion: Tuple (min%, max%) ej: (-20, 20)
            funcion_calculo: Función que calcula el resultado
            **kwargs: Otros parámetros necesarios
        """
        variaciones = np.linspace(
            parametro_base * (1 + rango_variacion[0]/100),
            parametro_base * (1 + rango_variacion[1]/100),
            20
        )
        
        resultados = []
        for valor in variaciones:
            resultado = funcion_calculo(valor, **kwargs)
            porcentaje = ((valor - parametro_base) / parametro_base) * 100
            resultados.append({
                'valor': valor,
                'porcentaje': porcentaje,
                'resultado': resultado
            })
        
        return resultados
    
    def analisis_caudal(self, caudal_base, salto_neto, eficiencia_turbina, 
                       eficiencia_generador, rango=(-30, 30)):
        """Analiza sensibilidad del caudal"""
        def calcular_potencia(caudal):
            pot_hid = self.calc_hidraulica.calcular_potencia_hidraulica(caudal, salto_neto)
            pot_turb = pot_hid * eficiencia_turbina
            pot_elec = pot_turb * eficiencia_generador
            return pot_elec
        
        return self.analizar_parametro(
            caudal_base, rango, calcular_potencia
        )
    
    def analisis_salto(self, salto_base, caudal, eficiencia_turbina,
                      eficiencia_generador, rango=(-20, 20)):
        """Analiza sensibilidad del salto neto"""
        def calcular_potencia(salto):
            pot_hid = self.calc_hidraulica.calcular_potencia_hidraulica(caudal, salto)
            pot_turb = pot_hid * eficiencia_turbina
            pot_elec = pot_turb * eficiencia_generador
            return pot_elec
        
        return self.analizar_parametro(
            salto_base, rango, calcular_potencia
        )
    
    def analisis_precio_energia(self, precio_base, energia_anual, 
                                costos_om, rango=(-40, 40)):
        """Analiza sensibilidad del precio de energía"""
        def calcular_ingreso_neto(precio):
            ingreso = energia_anual * precio * 1000  # MWh a kWh
            return ingreso - costos_om
        
        return self.analizar_parametro(
            precio_base, rango, calcular_ingreso_neto
        )
    
    def analisis_inversion(self, inversion_base, flujo_caja_anual, 
                          vida_util, tasa_descuento, rango=(-30, 30)):
        """Analiza sensibilidad de la inversión inicial"""
        def calcular_van(inversion):
            van = -inversion
            for año in range(1, vida_util + 1):
                van += flujo_caja_anual / ((1 + tasa_descuento) ** año)
            return van
        
        return self.analizar_parametro(
            inversion_base, rango, calcular_van
        )
    
    def analisis_tornado(self, parametros_base):
        """
        Genera análisis tipo tornado
        Muestra qué parámetros tienen mayor impacto
        
        Args:
            parametros_base: dict con parámetros base
        """
        resultados_tornado = []
        
        # Analizar cada parámetro
        parametros = [
            ('Caudal', 'caudal', 20),
            ('Salto Neto', 'salto', 15),
            ('Precio Energía', 'precio', 30),
            ('Inversión', 'inversion', 25),
            ('Eficiencia Turbina', 'eficiencia', 10)
        ]
        
        for nombre, key, variacion in parametros:
            valor_base = parametros_base.get(key, 0)
            if valor_base == 0:
                continue
            
            # Calcular resultado base
            resultado_base = self._calcular_resultado_completo(parametros_base)
            
            # Calcular con variación positiva
            params_pos = parametros_base.copy()
            params_pos[key] = valor_base * (1 + variacion/100)
            resultado_pos = self._calcular_resultado_completo(params_pos)
            
            # Calcular con variación negativa
            params_neg = parametros_base.copy()
            params_neg[key] = valor_base * (1 - variacion/100)
            resultado_neg = self._calcular_resultado_completo(params_neg)
            
            # Calcular impacto
            impacto_pos = ((resultado_pos - resultado_base) / resultado_base) * 100
            impacto_neg = ((resultado_neg - resultado_base) / resultado_base) * 100
            
            resultados_tornado.append({
                'parametro': nombre,
                'impacto_positivo': impacto_pos,
                'impacto_negativo': impacto_neg,
                'impacto_total': abs(impacto_pos) + abs(impacto_neg)
            })
        
        # Ordenar por impacto total
        resultados_tornado.sort(key=lambda x: x['impacto_total'], reverse=True)
        
        return resultados_tornado
    
    def _calcular_resultado_completo(self, parametros):
        """Calcula VAN con todos los parámetros"""
        caudal = parametros.get('caudal', 10)
        salto = parametros.get('salto', 85)
        eficiencia = parametros.get('eficiencia', 0.85)
        precio = parametros.get('precio', 0.08)
        inversion = parametros.get('inversion', 5000000)
        
        # Calcular potencia
        potencia = 9.81 * caudal * salto * eficiencia
        
        # Calcular energía anual (factor planta 0.7)
        energia_anual = potencia * 8760 * 0.7 / 1000  # MWh
        
        # Calcular VAN simplificado
        ingreso_anual = energia_anual * precio * 1000
        costos_om = inversion * 0.02
        flujo_neto = ingreso_anual - costos_om
        
        van = -inversion
        for año in range(1, 26):  # 25 años
            van += flujo_neto / ((1 + 0.10) ** año)
        
        return van
    
    def analisis_montecarlo(self, parametros_base, num_simulaciones=1000):
        """
        Simulación Monte Carlo para análisis de riesgo
        """
        resultados = []
        
        for _ in range(num_simulaciones):
            # Generar variaciones aleatorias
            params = parametros_base.copy()
            
            # Caudal: variación ±20%
            params['caudal'] = parametros_base['caudal'] * np.random.uniform(0.8, 1.2)
            
            # Salto: variación ±10%
            params['salto'] = parametros_base['salto'] * np.random.uniform(0.9, 1.1)
            
            # Precio: variación ±30%
            params['precio'] = parametros_base['precio'] * np.random.uniform(0.7, 1.3)
            
            # Inversión: variación ±20%
            params['inversion'] = parametros_base['inversion'] * np.random.uniform(0.8, 1.2)
            
            # Calcular resultado
            resultado = self._calcular_resultado_completo(params)
            resultados.append(resultado)
        
        # Calcular estadísticas
        resultados_array = np.array(resultados)
        
        return {
            'media': np.mean(resultados_array),
            'mediana': np.median(resultados_array),
            'std': np.std(resultados_array),
            'min': np.min(resultados_array),
            'max': np.max(resultados_array),
            'percentil_10': np.percentile(resultados_array, 10),
            'percentil_90': np.percentile(resultados_array, 90),
            'prob_van_positivo': np.sum(resultados_array > 0) / num_simulaciones * 100,
            'resultados': resultados
        }
    
    def analisis_escenarios(self, parametros_base):
        """
        Análisis de escenarios: Optimista, Base, Pesimista
        """
        escenarios = {}
        
        # Escenario Base
        escenarios['base'] = {
            'nombre': 'Escenario Base',
            'parametros': parametros_base.copy(),
            'resultado': self._calcular_resultado_completo(parametros_base)
        }
        
        # Escenario Optimista
        params_opt = parametros_base.copy()
        params_opt['caudal'] *= 1.15
        params_opt['precio'] *= 1.20
        params_opt['inversion'] *= 0.90
        escenarios['optimista'] = {
            'nombre': 'Escenario Optimista',
            'parametros': params_opt,
            'resultado': self._calcular_resultado_completo(params_opt)
        }
        
        # Escenario Pesimista
        params_pes = parametros_base.copy()
        params_pes['caudal'] *= 0.85
        params_pes['precio'] *= 0.80
        params_pes['inversion'] *= 1.15
        escenarios['pesimista'] = {
            'nombre': 'Escenario Pesimista',
            'parametros': params_pes,
            'resultado': self._calcular_resultado_completo(params_pes)
        }
        
        return escenarios

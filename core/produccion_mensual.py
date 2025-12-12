"""
Análisis de Producción Mensual Detallado
Calcula producción mes a mes considerando caudal variable y eficiencia
"""
import numpy as np
import calendar

class ProduccionMensual:
    def __init__(self):
        self.meses = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio',
                     'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre']
    
    def calcular_produccion_mensual(self, caudales_mensuales, salto_neto, 
                                   potencia_instalada, eficiencia_turbina,
                                   tipo_turbina='Francis'):
        """
        Calcula producción mensual detallada
        
        Args:
            caudales_mensuales: Lista de 12 caudales (m³/s)
            salto_neto: Salto neto (m)
            potencia_instalada: Potencia instalada (kW)
            eficiencia_turbina: Eficiencia nominal
            tipo_turbina: Tipo de turbina
        
        Returns:
            dict con producción mensual
        """
        resultados_mensuales = []
        
        # Caudal de diseño (para calcular carga)
        caudal_diseno = np.median(caudales_mensuales)
        
        for i, caudal in enumerate(caudales_mensuales):
            mes = self.meses[i]
            dias_mes = calendar.monthrange(2024, i+1)[1]
            horas_mes = dias_mes * 24
            
            # Porcentaje de carga
            porcentaje_carga = min((caudal / caudal_diseno) * 100, 100)
            
            # Eficiencia a carga parcial
            eficiencia_real = self._calcular_eficiencia_carga_parcial(
                porcentaje_carga, tipo_turbina, eficiencia_turbina
            )
            
            # Potencia disponible
            potencia_disponible = min(
                9.81 * caudal * salto_neto * eficiencia_real,
                potencia_instalada
            )
            
            # Energía mensual
            energia_mensual = potencia_disponible * horas_mes / 1000  # MWh
            
            # Factor de planta mensual
            factor_planta = (energia_mensual / (potencia_instalada * horas_mes / 1000)) * 100
            
            resultados_mensuales.append({
                'mes': mes,
                'dias': dias_mes,
                'caudal': caudal,
                'porcentaje_carga': porcentaje_carga,
                'eficiencia': eficiencia_real * 100,
                'potencia_disponible': potencia_disponible,
                'energia_mensual': energia_mensual,
                'factor_planta': factor_planta,
                'horas_operacion': horas_mes if caudal > 0 else 0
            })
        
        # Calcular totales anuales
        energia_anual = sum(r['energia_mensual'] for r in resultados_mensuales)
        horas_totales = 8760
        factor_planta_anual = (energia_anual / (potencia_instalada * horas_totales / 1000)) * 100
        
        return {
            'mensual': resultados_mensuales,
            'anual': {
                'energia_total': energia_anual,
                'factor_planta': factor_planta_anual,
                'horas_equivalentes': (energia_anual / potencia_instalada) * 1000,
                'produccion_promedio_mensual': energia_anual / 12
            }
        }
    
    def _calcular_eficiencia_carga_parcial(self, porcentaje_carga, tipo_turbina, eficiencia_nominal):
        """
        Calcula eficiencia a carga parcial según tipo de turbina
        
        Curvas típicas de eficiencia vs carga
        """
        if porcentaje_carga <= 0:
            return 0
        
        # Normalizar
        carga = porcentaje_carga / 100
        
        if tipo_turbina == 'Pelton':
            # Pelton mantiene buena eficiencia en amplio rango
            if carga < 0.2:
                factor = 0.70
            elif carga < 0.4:
                factor = 0.85
            elif carga < 0.6:
                factor = 0.95
            else:
                factor = 1.00
        
        elif tipo_turbina == 'Francis':
            # Francis tiene pico más definido
            if carga < 0.3:
                factor = 0.60
            elif carga < 0.5:
                factor = 0.80
            elif carga < 0.7:
                factor = 0.95
            elif carga < 1.1:
                factor = 1.00
            else:
                factor = 0.98
        
        elif tipo_turbina == 'Kaplan':
            # Kaplan con álabes ajustables mantiene eficiencia
            if carga < 0.3:
                factor = 0.75
            elif carga < 0.5:
                factor = 0.90
            else:
                factor = 1.00
        
        else:
            # Genérico
            factor = min(1.0, 0.5 + 0.5 * carga)
        
        return eficiencia_nominal * factor
    
    def calcular_con_mantenimiento(self, produccion_base, dias_mantenimiento_por_mes):
        """
        Ajusta producción considerando mantenimiento programado
        
        Args:
            produccion_base: Producción sin mantenimiento
            dias_mantenimiento_por_mes: dict {mes: dias}
        
        Returns:
            Producción ajustada
        """
        produccion_ajustada = []
        
        for resultado in produccion_base['mensual']:
            mes = resultado['mes']
            dias_mant = dias_mantenimiento_por_mes.get(mes, 0)
            
            if dias_mant > 0:
                # Reducir energía proporcionalmente
                factor_disponibilidad = (resultado['dias'] - dias_mant) / resultado['dias']
                energia_ajustada = resultado['energia_mensual'] * factor_disponibilidad
            else:
                energia_ajustada = resultado['energia_mensual']
            
            resultado_ajustado = resultado.copy()
            resultado_ajustado['energia_mensual'] = energia_ajustada
            resultado_ajustado['dias_mantenimiento'] = dias_mant
            resultado_ajustado['disponibilidad'] = ((resultado['dias'] - dias_mant) / resultado['dias']) * 100
            
            produccion_ajustada.append(resultado_ajustado)
        
        # Recalcular anual
        energia_anual = sum(r['energia_mensual'] for r in produccion_ajustada)
        
        return {
            'mensual': produccion_ajustada,
            'anual': {
                'energia_total': energia_anual,
                'energia_perdida_mantenimiento': produccion_base['anual']['energia_total'] - energia_anual,
                'dias_mantenimiento_total': sum(dias_mantenimiento_por_mes.values())
            }
        }
    
    def calcular_con_caudal_ecologico(self, produccion_base, caudal_ecologico):
        """
        Ajusta producción considerando caudal ecológico
        
        Args:
            produccion_base: Producción sin restricción
            caudal_ecologico: Caudal mínimo a mantener (m³/s)
        
        Returns:
            Producción ajustada
        """
        produccion_ajustada = []
        
        for resultado in produccion_base['mensual']:
            caudal_disponible = resultado['caudal']
            caudal_turbinado = max(0, caudal_disponible - caudal_ecologico)
            
            if caudal_turbinado <= 0:
                # No hay caudal para turbinar
                resultado_ajustado = resultado.copy()
                resultado_ajustado['energia_mensual'] = 0
                resultado_ajustado['caudal_turbinado'] = 0
                resultado_ajustado['caudal_ecologico'] = caudal_disponible
            else:
                # Recalcular con caudal reducido
                factor_reduccion = caudal_turbinado / caudal_disponible
                resultado_ajustado = resultado.copy()
                resultado_ajustado['energia_mensual'] *= factor_reduccion
                resultado_ajustado['caudal_turbinado'] = caudal_turbinado
                resultado_ajustado['caudal_ecologico'] = caudal_ecologico
            
            produccion_ajustada.append(resultado_ajustado)
        
        # Recalcular anual
        energia_anual = sum(r['energia_mensual'] for r in produccion_ajustada)
        
        return {
            'mensual': produccion_ajustada,
            'anual': {
                'energia_total': energia_anual,
                'energia_perdida_ecologico': produccion_base['anual']['energia_total'] - energia_anual,
                'caudal_ecologico': caudal_ecologico
            }
        }
    
    def analizar_estacionalidad(self, produccion_mensual):
        """
        Analiza estacionalidad de la producción
        
        Returns:
            dict con análisis de estacionalidad
        """
        energias = [r['energia_mensual'] for r in produccion_mensual['mensual']]
        
        # Identificar temporadas
        energia_promedio = np.mean(energias)
        
        temporada_alta = []
        temporada_media = []
        temporada_baja = []
        
        for i, energia in enumerate(energias):
            mes = self.meses[i]
            if energia > energia_promedio * 1.2:
                temporada_alta.append(mes)
            elif energia < energia_promedio * 0.8:
                temporada_baja.append(mes)
            else:
                temporada_media.append(mes)
        
        # Calcular variabilidad
        coef_variacion = (np.std(energias) / np.mean(energias)) * 100
        
        return {
            'temporada_alta': temporada_alta,
            'temporada_media': temporada_media,
            'temporada_baja': temporada_baja,
            'coeficiente_variacion': coef_variacion,
            'mes_mayor_produccion': self.meses[np.argmax(energias)],
            'mes_menor_produccion': self.meses[np.argmin(energias)],
            'energia_maxima': max(energias),
            'energia_minima': min(energias),
            'relacion_max_min': max(energias) / min(energias) if min(energias) > 0 else 0
        }
    
    def calcular_ingresos_mensuales(self, produccion_mensual, precio_energia,
                                   tarifa_diferenciada=None):
        """
        Calcula ingresos mensuales
        
        Args:
            produccion_mensual: Producción mensual
            precio_energia: Precio base (USD/kWh)
            tarifa_diferenciada: dict {mes: precio} para tarifas estacionales
        
        Returns:
            dict con ingresos mensuales
        """
        ingresos_mensuales = []
        
        for resultado in produccion_mensual['mensual']:
            mes = resultado['mes']
            energia = resultado['energia_mensual']
            
            # Precio según temporada
            if tarifa_diferenciada and mes in tarifa_diferenciada:
                precio = tarifa_diferenciada[mes]
            else:
                precio = precio_energia
            
            ingreso = energia * precio * 1000  # MWh a kWh
            
            ingresos_mensuales.append({
                'mes': mes,
                'energia': energia,
                'precio': precio,
                'ingreso': ingreso
            })
        
        ingreso_anual = sum(r['ingreso'] for r in ingresos_mensuales)
        
        return {
            'mensual': ingresos_mensuales,
            'anual': {
                'ingreso_total': ingreso_anual,
                'ingreso_promedio_mensual': ingreso_anual / 12,
                'precio_promedio': ingreso_anual / (produccion_mensual['anual']['energia_total'] * 1000)
            }
        }

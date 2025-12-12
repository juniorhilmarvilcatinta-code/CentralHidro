"""
Módulo de Múltiples Unidades Generadoras
Calcula configuraciones con 2, 3, 4+ turbinas
"""
import numpy as np
from core.hidraulica_calculator import HidraulicaCalculator

class MultiplesUnidades:
    def __init__(self):
        self.calc = HidraulicaCalculator()
    
    def calcular_configuracion(self, caudal_total, salto_neto, num_unidades, 
                              eficiencia_turbina, eficiencia_generador):
        """
        Calcula configuración con múltiples unidades
        
        Args:
            caudal_total: Caudal total disponible (m³/s)
            salto_neto: Salto neto (m)
            num_unidades: Número de turbinas
            eficiencia_turbina: Eficiencia de cada turbina
            eficiencia_generador: Eficiencia del generador
        
        Returns:
            dict con resultados de la configuración
        """
        # Caudal por unidad
        caudal_unitario = caudal_total / num_unidades
        
        # Potencia por unidad
        potencia_unitaria = self.calc.calcular_potencia_hidraulica(caudal_unitario, salto_neto)
        potencia_turbina_unit = potencia_unitaria * eficiencia_turbina
        potencia_electrica_unit = potencia_turbina_unit * eficiencia_generador
        
        # Potencia total
        potencia_total = potencia_electrica_unit * num_unidades
        
        # Disponibilidad (probabilidad de que al menos una unidad funcione)
        disponibilidad_unitaria = 0.95  # 95% típico
        disponibilidad_total = 1 - (1 - disponibilidad_unitaria) ** num_unidades
        
        # Factor de utilización
        factor_utilizacion = self._calcular_factor_utilizacion(num_unidades)
        
        # Energía anual considerando disponibilidad
        horas_año = 8760
        energia_anual = potencia_total * horas_año * disponibilidad_total * factor_utilizacion / 1000  # MWh
        
        return {
            'num_unidades': num_unidades,
            'caudal_unitario': caudal_unitario,
            'potencia_unitaria': potencia_electrica_unit,
            'potencia_total': potencia_total,
            'disponibilidad': disponibilidad_total * 100,
            'factor_utilizacion': factor_utilizacion * 100,
            'energia_anual': energia_anual,
            'factor_planta_efectivo': disponibilidad_total * factor_utilizacion * 100
        }
    
    def _calcular_factor_utilizacion(self, num_unidades):
        """Calcula factor de utilización según número de unidades"""
        # Con más unidades, mejor aprovechamiento de caudales variables
        if num_unidades == 1:
            return 0.70
        elif num_unidades == 2:
            return 0.75
        elif num_unidades == 3:
            return 0.78
        else:
            return 0.80
    
    def comparar_configuraciones(self, caudal_total, salto_neto, 
                                eficiencia_turbina, eficiencia_generador,
                                max_unidades=4):
        """
        Compara diferentes configuraciones (1, 2, 3, 4 unidades)
        
        Returns:
            list de configuraciones
        """
        configuraciones = []
        
        for n in range(1, max_unidades + 1):
            config = self.calcular_configuracion(
                caudal_total, salto_neto, n,
                eficiencia_turbina, eficiencia_generador
            )
            configuraciones.append(config)
        
        return configuraciones
    
    def recomendar_configuracion(self, caudal_total, salto_neto, 
                                eficiencia_turbina, eficiencia_generador):
        """
        Recomienda la mejor configuración
        
        Returns:
            dict con configuración recomendada y justificación
        """
        configs = self.comparar_configuraciones(
            caudal_total, salto_neto,
            eficiencia_turbina, eficiencia_generador
        )
        
        # Criterios de selección
        potencia_total = configs[0]['potencia_total']
        
        if potencia_total < 500:
            # Micro/Mini: 1 unidad
            recomendada = configs[0]
            razon = "Potencia baja - 1 unidad es más económica"
        elif potencia_total < 2000:
            # Pequeña: 2 unidades
            recomendada = configs[1] if len(configs) > 1 else configs[0]
            razon = "2 unidades - Balance entre costo y confiabilidad"
        elif potencia_total < 10000:
            # Mediana: 2-3 unidades
            recomendada = configs[2] if len(configs) > 2 else configs[1]
            razon = "3 unidades - Mejor aprovechamiento de caudal variable"
        else:
            # Grande: 3-4 unidades
            recomendada = configs[3] if len(configs) > 3 else configs[2]
            razon = "4 unidades - Máxima confiabilidad y flexibilidad"
        
        return {
            'configuracion': recomendada,
            'razon': razon,
            'todas': configs
        }
    
    def calcular_operacion_parcial(self, caudal_disponible, caudal_total, 
                                   num_unidades, potencia_unitaria):
        """
        Calcula operación con caudal parcial
        
        Args:
            caudal_disponible: Caudal actual disponible
            caudal_total: Caudal de diseño total
            num_unidades: Número de unidades instaladas
            potencia_unitaria: Potencia de cada unidad
        
        Returns:
            dict con estrategia de operación
        """
        caudal_unitario = caudal_total / num_unidades
        
        # Determinar cuántas unidades operar
        unidades_operando = min(
            num_unidades,
            int(np.ceil(caudal_disponible / caudal_unitario))
        )
        
        if unidades_operando == 0:
            return {
                'unidades_operando': 0,
                'potencia_generada': 0,
                'eficiencia_operacion': 0,
                'estrategia': 'Caudal insuficiente - Central detenida'
            }
        
        # Caudal por unidad operando
        caudal_por_unidad = caudal_disponible / unidades_operando
        
        # Porcentaje de carga
        porcentaje_carga = (caudal_por_unidad / caudal_unitario) * 100
        
        # Eficiencia a carga parcial (aproximada)
        if porcentaje_carga < 30:
            eficiencia_parcial = 0.60
        elif porcentaje_carga < 50:
            eficiencia_parcial = 0.75
        elif porcentaje_carga < 80:
            eficiencia_parcial = 0.85
        else:
            eficiencia_parcial = 0.90
        
        # Potencia generada
        potencia_generada = potencia_unitaria * unidades_operando * (porcentaje_carga / 100) * eficiencia_parcial
        
        return {
            'unidades_operando': unidades_operando,
            'unidades_detenidas': num_unidades - unidades_operando,
            'caudal_por_unidad': caudal_por_unidad,
            'porcentaje_carga': porcentaje_carga,
            'eficiencia_operacion': eficiencia_parcial * 100,
            'potencia_generada': potencia_generada,
            'estrategia': f"Operar {unidades_operando} de {num_unidades} unidades"
        }
    
    def analizar_mantenimiento(self, num_unidades, potencia_unitaria, 
                              dias_mantenimiento=15):
        """
        Analiza impacto del mantenimiento programado
        
        Args:
            num_unidades: Número de unidades
            potencia_unitaria: Potencia de cada unidad
            dias_mantenimiento: Días de mantenimiento por unidad/año
        
        Returns:
            dict con análisis de mantenimiento
        """
        potencia_total = potencia_unitaria * num_unidades
        
        # Energía perdida por mantenimiento
        horas_mantenimiento = dias_mantenimiento * 24
        energia_perdida_por_unidad = potencia_unitaria * horas_mantenimiento / 1000  # MWh
        energia_perdida_total = energia_perdida_por_unidad * num_unidades
        
        # Potencia disponible durante mantenimiento
        potencia_durante_mant = potencia_unitaria * (num_unidades - 1)
        porcentaje_disponible = (potencia_durante_mant / potencia_total) * 100
        
        return {
            'dias_mantenimiento_total': dias_mantenimiento * num_unidades,
            'energia_perdida': energia_perdida_total,
            'potencia_durante_mantenimiento': potencia_durante_mant,
            'porcentaje_disponible': porcentaje_disponible,
            'redundancia': num_unidades > 1
        }
    
    def calcular_costo_incremental(self, num_unidades, costo_base_unidad):
        """
        Calcula costo incremental por agregar unidades
        
        Args:
            num_unidades: Número de unidades
            costo_base_unidad: Costo de una unidad base
        
        Returns:
            dict con análisis de costos
        """
        # Factor de economía de escala
        factores = {
            1: 1.00,
            2: 0.90,  # 10% descuento
            3: 0.85,  # 15% descuento
            4: 0.82   # 18% descuento
        }
        
        factor = factores.get(num_unidades, 0.80)
        costo_total = costo_base_unidad * num_unidades * factor
        costo_por_unidad = costo_total / num_unidades
        
        return {
            'num_unidades': num_unidades,
            'costo_unitario': costo_por_unidad,
            'costo_total': costo_total,
            'ahorro_por_escala': (1 - factor) * 100,
            'costo_incremental': costo_por_unidad if num_unidades == 1 else costo_por_unidad - (costo_base_unidad * factores.get(num_unidades-1, 0.85))
        }

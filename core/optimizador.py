"""
Optimizador Automático
Encuentra la mejor configuración para maximizar VAN o minimizar costos
"""
import numpy as np
from scipy.optimize import minimize, differential_evolution
from core.hidraulica_calculator import HidraulicaCalculator
from core.turbina_selector import TurbinaSelector

class Optimizador:
    def __init__(self):
        self.calc_hidraulica = HidraulicaCalculator()
        self.selector_turbina = TurbinaSelector()
    
    def optimizar_diametro_tuberia(self, caudal, longitud, salto_bruto, 
                                   costo_tuberia_por_m3=5000):
        """
        Optimiza el diámetro de tubería para maximizar VAN
        
        Args:
            caudal: Caudal de diseño (m³/s)
            longitud: Longitud de tubería (m)
            salto_bruto: Salto bruto (m)
            costo_tuberia_por_m3: Costo por m³ de tubería (USD)
        
        Returns:
            dict con diámetro óptimo y análisis
        """
        def objetivo(diametro):
            """Función objetivo: -VAN (para minimizar)"""
            d = diametro[0]
            
            # Calcular pérdidas
            perdidas = self.calc_hidraulica.calcular_perdidas_tuberia(
                longitud, d, caudal, rugosidad=0.0015
            )
            
            velocidad = self.calc_hidraulica.calcular_velocidad_tuberia(caudal, d)
            perdidas_sing = self.calc_hidraulica.calcular_perdidas_singulares(velocidad, 2.5)
            
            salto_neto = salto_bruto - perdidas - perdidas_sing
            
            if salto_neto <= 0:
                return 1e10  # Penalización
            
            # Potencia
            potencia = self.calc_hidraulica.calcular_potencia_hidraulica(caudal, salto_neto)
            potencia_elec = potencia * 0.85  # Eficiencia global
            
            # Energía anual
            energia_anual = potencia_elec * 8760 * 0.70 / 1000  # MWh
            
            # Ingresos
            precio_energia = 0.08  # USD/kWh
            ingreso_anual = energia_anual * precio_energia * 1000
            
            # Costos
            volumen_tuberia = np.pi * (d/2)**2 * longitud
            costo_tuberia = volumen_tuberia * costo_tuberia_por_m3
            costo_om = costo_tuberia * 0.02
            
            # VAN simplificado (25 años, 10% descuento)
            van = -costo_tuberia
            for año in range(1, 26):
                van += (ingreso_anual - costo_om) / ((1 + 0.10) ** año)
            
            return -van  # Negativo para minimizar
        
        # Optimizar
        resultado = minimize(
            objetivo,
            x0=[1.0],  # Diámetro inicial
            bounds=[(0.3, 5.0)],  # Límites
            method='L-BFGS-B'
        )
        
        diametro_optimo = resultado.x[0]
        van_optimo = -resultado.fun
        
        # Calcular detalles
        perdidas = self.calc_hidraulica.calcular_perdidas_tuberia(
            longitud, diametro_optimo, caudal, rugosidad=0.0015
        )
        velocidad = self.calc_hidraulica.calcular_velocidad_tuberia(caudal, diametro_optimo)
        perdidas_sing = self.calc_hidraulica.calcular_perdidas_singulares(velocidad, 2.5)
        salto_neto = salto_bruto - perdidas - perdidas_sing
        potencia = self.calc_hidraulica.calcular_potencia_hidraulica(caudal, salto_neto) * 0.85
        
        return {
            'diametro_optimo': diametro_optimo,
            'van_optimo': van_optimo,
            'salto_neto': salto_neto,
            'perdidas_totales': perdidas + perdidas_sing,
            'velocidad': velocidad,
            'potencia': potencia,
            'exito': resultado.success
        }
    
    def optimizar_configuracion_completa(self, caudal_total, salto_bruto, 
                                        longitud_tuberia, precio_energia=0.08):
        """
        Optimiza configuración completa: diámetro + número de unidades
        
        Returns:
            dict con configuración óptima
        """
        mejores_configs = []
        
        # Probar diferentes números de unidades
        for num_unidades in range(1, 5):
            caudal_unitario = caudal_total / num_unidades
            
            # Optimizar diámetro para esta configuración
            resultado_diam = self.optimizar_diametro_tuberia(
                caudal_unitario, longitud_tuberia, salto_bruto
            )
            
            if resultado_diam['exito']:
                # Calcular VAN total considerando múltiples unidades
                potencia_unitaria = resultado_diam['potencia']
                potencia_total = potencia_unitaria * num_unidades
                
                # Energía con factor de utilización
                factor_util = 0.70 + (num_unidades - 1) * 0.025  # Mejora con más unidades
                energia_anual = potencia_total * 8760 * factor_util / 1000
                
                # Costos
                volumen_tuberia = np.pi * (resultado_diam['diametro_optimo']/2)**2 * longitud_tuberia
                costo_tuberia_unit = volumen_tuberia * 5000
                costo_turbina_unit = potencia_unitaria * 1500  # USD/kW
                costo_total = (costo_tuberia_unit + costo_turbina_unit) * num_unidades
                
                # Economía de escala
                if num_unidades == 2:
                    costo_total *= 0.90
                elif num_unidades == 3:
                    costo_total *= 0.85
                elif num_unidades >= 4:
                    costo_total *= 0.82
                
                # VAN
                ingreso_anual = energia_anual * precio_energia * 1000
                costo_om = costo_total * 0.02
                
                van = -costo_total
                for año in range(1, 26):
                    van += (ingreso_anual - costo_om) / ((1 + 0.10) ** año)
                
                mejores_configs.append({
                    'num_unidades': num_unidades,
                    'diametro': resultado_diam['diametro_optimo'],
                    'potencia_total': potencia_total,
                    'energia_anual': energia_anual,
                    'costo_total': costo_total,
                    'van': van,
                    'salto_neto': resultado_diam['salto_neto'],
                    'velocidad': resultado_diam['velocidad']
                })
        
        # Encontrar mejor configuración
        if mejores_configs:
            mejor = max(mejores_configs, key=lambda x: x['van'])
            return {
                'configuracion_optima': mejor,
                'todas_configuraciones': mejores_configs,
                'exito': True
            }
        else:
            return {'exito': False, 'mensaje': 'No se encontró configuración viable'}
    
    def optimizar_precio_venta(self, potencia_instalada, energia_anual, 
                               inversion_total, tir_objetivo=12):
        """
        Calcula precio mínimo de venta para alcanzar TIR objetivo
        
        Args:
            potencia_instalada: Potencia instalada (kW)
            energia_anual: Energía anual (MWh)
            inversion_total: Inversión total (USD)
            tir_objetivo: TIR objetivo (%)
        
        Returns:
            dict con precio mínimo
        """
        def calcular_van(precio):
            """Calcula VAN para un precio dado"""
            ingreso_anual = energia_anual * precio * 1000
            costo_om = inversion_total * 0.02
            flujo_neto = ingreso_anual - costo_om
            
            van = -inversion_total
            for año in range(1, 26):
                van += flujo_neto / ((1 + tir_objetivo/100) ** año)
            
            return van
        
        # Buscar precio que da VAN = 0
        resultado = minimize(
            lambda p: abs(calcular_van(p[0])),
            x0=[0.08],
            bounds=[(0.01, 0.50)],
            method='L-BFGS-B'
        )
        
        precio_minimo = resultado.x[0]
        
        return {
            'precio_minimo': precio_minimo,
            'tir_objetivo': tir_objetivo,
            'ingreso_anual_minimo': energia_anual * precio_minimo * 1000,
            'exito': resultado.success
        }
    
    def analisis_sensibilidad_optimizacion(self, config_base):
        """
        Analiza robustez de la configuración óptima
        
        Returns:
            dict con análisis de sensibilidad
        """
        variaciones = [-20, -10, 0, 10, 20]  # Porcentajes
        resultados = {
            'caudal': [],
            'salto': [],
            'precio': [],
            'costo': []
        }
        
        # Variar caudal
        for var in variaciones:
            caudal_var = config_base['caudal'] * (1 + var/100)
            # Recalcular VAN...
            resultados['caudal'].append({
                'variacion': var,
                'van': 0  # Placeholder
            })
        
        return resultados
    
    def recomendar_mejoras(self, config_actual):
        """
        Recomienda mejoras a la configuración actual
        
        Returns:
            list de recomendaciones
        """
        recomendaciones = []
        
        # Analizar velocidad
        if config_actual.get('velocidad', 0) > 5:
            recomendaciones.append({
                'tipo': 'Diámetro',
                'mensaje': 'Aumentar diámetro de tubería para reducir velocidad',
                'impacto': 'Reduce pérdidas, aumenta potencia',
                'prioridad': 'Alta'
            })
        
        # Analizar pérdidas
        perdidas_pct = (config_actual.get('perdidas_totales', 0) / 
                       config_actual.get('salto_bruto', 1)) * 100
        if perdidas_pct > 10:
            recomendaciones.append({
                'tipo': 'Pérdidas',
                'mensaje': 'Pérdidas altas (>10%). Revisar diseño de tubería',
                'impacto': 'Mejora significativa en potencia',
                'prioridad': 'Alta'
            })
        
        # Analizar número de unidades
        potencia = config_actual.get('potencia_total', 0)
        num_unidades = config_actual.get('num_unidades', 1)
        
        if potencia > 2000 and num_unidades == 1:
            recomendaciones.append({
                'tipo': 'Unidades',
                'mensaje': 'Considerar 2-3 unidades para mayor confiabilidad',
                'impacto': 'Mejora disponibilidad y aprovechamiento',
                'prioridad': 'Media'
            })
        
        # Analizar VAN
        van = config_actual.get('van', 0)
        if van < 0:
            recomendaciones.append({
                'tipo': 'Económico',
                'mensaje': 'VAN negativo. Revisar precio de venta o reducir costos',
                'impacto': 'Crítico para viabilidad',
                'prioridad': 'Crítica'
            })
        
        return recomendaciones

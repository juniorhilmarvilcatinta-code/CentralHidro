
import numpy as np
import numpy_financial as npf

class FinancialAnalyzer:
    """
    Módulo de Análisis Económico y Financiero (RETScreen Style)
    Calcula ROI, NPV, LCOE, Payback, etc.
    """
    def __init__(self, params):
        """
        params: dict con:
            - inversion_total: float ($)
            - costos_om_anual: float ($/año)
            - ingresos_anuales: float ($/año)
            - tasa_descuento: float (%, ej 0.10)
            - vida_util: int (años)
            - tasa_inflacion: float (%, opcional)
            - tasa_incremento_energia: float (%, opcional)
        """
        self.inv = params.get('inversion_total', 0)
        self.om = params.get('costos_om_anual', 0)
        self.ingresos = params.get('ingresos_anuales', 0)
        self.tasa_desc = params.get('tasa_descuento', 0.10)
        self.vida = int(params.get('vida_util', 20))
        self.inflacion = params.get('tasa_inflacion', 0.02)
        self.inc_energia = params.get('tasa_incremento_energia', 0.02)

    def calcular_flujo_caja(self):
        flujos = [-self.inv] # Año 0
        for i in range(1, self.vida + 1):
            # Ajuste por inflación
            ingreso_ajustado = self.ingresos * ((1 + self.inc_energia) ** (i-1))
            om_ajustado = self.om * ((1 + self.inflacion) ** (i-1))
            flujo_neto = ingreso_ajustado - om_ajustado
            flujos.append(flujo_neto)
        return flujos

    def calcular_indicadores(self):
        flujos = self.calcular_flujo_caja()
        
        # NPV (Valor Presente Neto)
        npv = npf.npv(self.tasa_desc, flujos)
        
        # IRR (Tasa Interna de Retorno)
        try:
            irr = npf.irr(flujos)
        except:
            irr = 0.0
            
        # Payback Simple
        payback = 0
        acumulado = -self.inv
        for i, f in enumerate(flujos[1:], 1):
            acumulado += f
            if acumulado >= 0:
                payback = i - (acumulado - f) / f # Interpolación lineal simple
                break
        
        return {
            "npv": round(npv, 2),
            "irr": round(irr * 100, 2),
            "payback": round(payback, 1) if payback > 0 else "No recupera",
            "roi": round((sum(flujos) - self.inv) / self.inv * 100, 2) if self.inv > 0 else 0,
            "flujo_caja": [round(f, 2) for f in flujos]
        }

class EmissionAnalyzer:
    """
    Calculadora de Emisiones de GEI
    """
    FACTORES_EMISION = {
        'red_electrica_promedio': 0.4, # tCO2/MWh (Ejemplo global)
        'gas_natural': 0.2,
        'diesel': 0.27
    }
    
    @staticmethod
    def calcular_reduccion(energia_mwh_anual, factor_base='red_electrica_promedio'):
        factor = EmissionAnalyzer.FACTORES_EMISION.get(factor_base, 0.4)
        reduccion_tco2 = energia_mwh_anual * factor
        
        return {
            "reduccion_tco2_anual": round(reduccion_tco2, 2),
            "autos_equivalentes": round(reduccion_tco2 / 4.6, 1), # 4.6 tCO2/auto/año aprox
            "hectareas_bosque": round(reduccion_tco2 / 0.7, 1) # 0.7 tCO2/ha/año absorción
        }

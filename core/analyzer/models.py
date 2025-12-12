
from abc import ABC, abstractmethod

class EnergySystem(ABC):
    @abstractmethod
    def calcular_produccion(self):
        pass

class HydroSystem(EnergySystem):
    def __init__(self, caudal_diseno, salto_neto, eficiencia=0.90):
        self.q = caudal_diseno
        self.h = salto_neto
        self.eff = eficiencia
        
    def calcular_produccion(self):
        # P = 9.81 * Q * H * eff
        potencia_kw = 9.81 * self.q * self.h * self.eff
        # Estimación Energía (Factor de planta default 0.6 si no hay curva)
        energia_mwh = (potencia_kw * 8760 * 0.6) / 1000
        return {
            "potencia_instalada_kw": round(potencia_kw, 2),
            "energia_anual_mwh": round(energia_mwh, 2)
        }

class SolarSystem(EnergySystem):
    def __init__(self, area_paneles, irradiancia_promedio, eficiencia_panel=0.20, pr=0.75):
        self.area = area_paneles
        self.ghi = irradiancia_promedio # kWh/m2/día
        self.eff = eficiencia_panel
        self.pr = pr # Performance Ratio
        
    def calcular_produccion(self):
        # E = A * r * H * PR
        # H_anual = ghi * 365
        h_anual = self.ghi * 365
        energia_kwh = self.area * self.eff * h_anual * self.pr
        return {
            "potencia_pico_kw": round(self.area * self.eff, 2), # STC aprox
            "energia_anual_mwh": round(energia_kwh / 1000, 2)
        }

class WindSystem(EnergySystem):
    def __init__(self, num_turbinas, diametro, velocidad_viento, eficiencia=0.40):
        self.n = num_turbinas
        self.d = diametro
        self.v = velocidad_viento
        self.eff = eficiencia
        
    def calcular_produccion(self):
        # P = 0.5 * rho * A * v^3 * Cp
        # rho = 1.225 kg/m3 standard
        area = 3.14159 * (self.d/2)**2
        potencia_w = 0.5 * 1.225 * area * (self.v**3) * self.eff
        potencia_total_kw = (potencia_w * self.n) / 1000
        
        # Weibull simplificado para energía (estimación burda)
        energia_mwh = (potencia_total_kw * 8760 * 0.35) / 1000 # Capacity factor 0.35 default
        
        return {
            "potencia_total_kw": round(potencia_total_kw, 2),
            "energia_anual_mwh": round(energia_mwh, 2)
        }

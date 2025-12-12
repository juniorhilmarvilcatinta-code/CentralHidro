import numpy as np

class HidraulicaCalculator:
    def __init__(self):
        self.g = 9.81  # Aceleración de la gravedad (m/s²)
        self.rho = 1000  # Densidad del agua (kg/m³)
    
    def calcular_salto_bruto(self, nivel_embalse, nivel_descarga):
        """Calcula el salto bruto"""
        return nivel_embalse - nivel_descarga
    
    def calcular_perdidas_tuberia(self, longitud, diametro, caudal, rugosidad=0.0015):
        """
        Calcula pérdidas por fricción en tubería forzada
        Usando ecuación de Darcy-Weisbach
        """
        # Velocidad del flujo
        area = np.pi * (diametro / 2) ** 2
        velocidad = caudal / area
        
        # Número de Reynolds
        viscosidad = 1.004e-6  # m²/s a 20°C
        reynolds = (velocidad * diametro) / viscosidad
        
        # Factor de fricción (aproximación de Swamee-Jain)
        f = 0.25 / (np.log10(rugosidad / (3.7 * diametro) + 5.74 / (reynolds ** 0.9))) ** 2
        
        # Pérdida de carga
        h_f = f * (longitud / diametro) * (velocidad ** 2) / (2 * self.g)
        
        return h_f
    
    def calcular_perdidas_singulares(self, velocidad, coef_perdidas):
        """
        Calcula pérdidas singulares (codos, válvulas, etc.)
        coef_perdidas: suma de coeficientes K
        """
        h_s = coef_perdidas * (velocidad ** 2) / (2 * self.g)
        return h_s
    
    def calcular_salto_neto(self, salto_bruto, perdidas_totales):
        """Calcula el salto neto"""
        return salto_bruto - perdidas_totales
    
    def calcular_potencia_hidraulica(self, caudal, salto_neto):
        """Calcula la potencia hidráulica disponible (kW)"""
        potencia = self.rho * self.g * caudal * salto_neto / 1000
        return potencia
    
    def calcular_potencia_turbina(self, caudal, salto_neto, eficiencia_turbina):
        """Calcula la potencia en el eje de la turbina (kW)"""
        potencia_hidraulica = self.calcular_potencia_hidraulica(caudal, salto_neto)
        return potencia_hidraulica * eficiencia_turbina
    
    def calcular_potencia_generador(self, potencia_turbina, eficiencia_generador):
        """Calcula la potencia eléctrica generada (kW)"""
        return potencia_turbina * eficiencia_generador
    
    def calcular_velocidad_tuberia(self, caudal, diametro):
        """Calcula la velocidad del agua en la tubería"""
        area = np.pi * (diametro / 2) ** 2
        return caudal / area
    
    def calcular_golpe_ariete(self, velocidad, longitud, tiempo_cierre):
        """
        Calcula la sobrepresión por golpe de ariete
        Fórmula de Allievi simplificada
        """
        # Celeridad de la onda (aproximada)
        c = 1000  # m/s (típico para tuberías de acero)
        
        # Sobrepresión
        delta_h = (c * velocidad) / self.g
        
        return delta_h
    
    def dimensionar_tuberia(self, caudal, velocidad_max=5.0):
        """
        Dimensiona el diámetro de tubería basado en velocidad máxima recomendada
        Velocidad típica: 3-5 m/s
        """
        area_necesaria = caudal / velocidad_max
        diametro = np.sqrt(4 * area_necesaria / np.pi)
        
        # Redondear a diámetros comerciales
        diametros_comerciales = [0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.5, 2.0, 2.5, 3.0]
        diametro_comercial = min([d for d in diametros_comerciales if d >= diametro], default=3.0)
        
        return diametro_comercial

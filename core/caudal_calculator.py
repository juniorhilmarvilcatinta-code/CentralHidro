import numpy as np
import pandas as pd

class CaudalCalculator:
    def __init__(self):
        self.caudales_mensuales = []
        self.caudales_diarios = []
    
    def set_caudales_mensuales(self, caudales):
        """Establece los caudales mensuales"""
        self.caudales_mensuales = np.array(caudales)
    
    def cargar_datos(self, filename):
        """Carga datos desde archivo CSV o Excel"""
        if filename.endswith('.csv'):
            df = pd.read_csv(filename)
        elif filename.endswith('.xlsx'):
            df = pd.read_excel(filename)
        else:
            raise ValueError("Formato de archivo no soportado")
        
        self.caudales_mensuales = df.iloc[:, 0].values
    
    def calcular_curva_duracion(self, num_puntos=100):
        """Calcula la curva de duración de caudales"""
        if len(self.caudales_mensuales) == 0:
            raise ValueError("No hay datos de caudales")
        
        # Ordenar caudales de mayor a menor
        caudales_ordenados = np.sort(self.caudales_mensuales)[::-1]
        
        # Interpolar para obtener más puntos
        x_original = np.linspace(0, 100, len(caudales_ordenados))
        x_nuevo = np.linspace(0, 100, num_puntos)
        curva = np.interp(x_nuevo, x_original, caudales_ordenados)
        
        return curva
    
    def calcular_estadisticas(self):
        """Calcula estadísticas de los caudales"""
        return {
            'max': np.max(self.caudales_mensuales),
            'min': np.min(self.caudales_mensuales),
            'promedio': np.mean(self.caudales_mensuales),
            'mediana': np.median(self.caudales_mensuales),
            'std': np.std(self.caudales_mensuales)
        }
    
    def calcular_caudal_diseno(self, probabilidad=50):
        """Calcula el caudal de diseño para una probabilidad dada"""
        curva = self.calcular_curva_duracion()
        idx = int(probabilidad)
        return curva[idx]
    
    def calcular_intervalos_frecuencia(self, num_intervalos=100):
        """Calcula intervalos de frecuencia para la curva de duración"""
        q_max = np.max(self.caudales_mensuales)
        q_min = np.min(self.caudales_mensuales)
        rango = q_max - q_min
        intervalo = rango / num_intervalos
        
        intervalos = []
        for i in range(num_intervalos):
            q_inferior = q_min + i * intervalo
            q_superior = q_min + (i + 1) * intervalo
            intervalos.append({
                'intervalo': i + 1,
                'q_inferior': q_inferior,
                'q_superior': q_superior,
                'q_medio': (q_inferior + q_superior) / 2
            })
        
        return intervalos

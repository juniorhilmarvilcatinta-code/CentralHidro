import numpy as np

class TurbinaSelector:
    def __init__(self):
        # Rangos típicos de aplicación para cada tipo de turbina
        self.turbinas = {
            'Pelton': {
                'salto_min': 50,
                'salto_max': 1500,
                'caudal_min': 0.1,
                'caudal_max': 50,
                'eficiencia': 0.85,
                'velocidad_especifica_min': 5,
                'velocidad_especifica_max': 30,
                'descripcion': 'Turbina de acción para altos saltos y caudales bajos a medios'
            },
            'Francis': {
                'salto_min': 10,
                'salto_max': 700,
                'caudal_min': 1,
                'caudal_max': 700,
                'eficiencia': 0.90,
                'velocidad_especifica_min': 60,
                'velocidad_especifica_max': 450,
                'descripcion': 'Turbina de reacción para saltos y caudales medios'
            },
            'Kaplan': {
                'salto_min': 2,
                'salto_max': 70,
                'caudal_min': 5,
                'caudal_max': 1000,
                'eficiencia': 0.88,
                'velocidad_especifica_min': 300,
                'velocidad_especifica_max': 1000,
                'descripcion': 'Turbina de reacción para bajos saltos y altos caudales'
            },
            'Turgo': {
                'salto_min': 50,
                'salto_max': 250,
                'caudal_min': 0.1,
                'caudal_max': 10,
                'eficiencia': 0.82,
                'velocidad_especifica_min': 20,
                'velocidad_especifica_max': 70,
                'descripcion': 'Turbina de acción, alternativa a Pelton para saltos medios'
            },
            'Crossflow': {
                'salto_min': 5,
                'salto_max': 200,
                'caudal_min': 0.05,
                'caudal_max': 10,
                'eficiencia': 0.75,
                'velocidad_especifica_min': 20,
                'velocidad_especifica_max': 200,
                'descripcion': 'Turbina de flujo cruzado, económica para pequeñas centrales'
            }
        }
    
    def calcular_velocidad_especifica(self, potencia_kw, salto_neto, rpm=None):
        """
        Calcula la velocidad específica de la turbina
        Ns = N * sqrt(P) / H^(5/4)
        """
        if rpm is None:
            rpm = self.estimar_rpm(salto_neto)
        
        ns = rpm * np.sqrt(potencia_kw) / (salto_neto ** 1.25)
        return ns
    
    def estimar_rpm(self, salto_neto):
        """Estima RPM típicas según el salto"""
        if salto_neto > 300:
            return 750
        elif salto_neto > 100:
            return 600
        elif salto_neto > 50:
            return 500
        elif salto_neto > 20:
            return 375
        else:
            return 250
    
    def seleccionar_turbina(self, salto_neto, caudal, potencia_kw=None):
        """
        Selecciona el tipo de turbina más adecuado
        Retorna lista de turbinas recomendadas ordenadas por idoneidad
        """
        if potencia_kw is None:
            potencia_kw = 9.81 * caudal * salto_neto * 0.85  # Estimación
        
        ns = self.calcular_velocidad_especifica(potencia_kw, salto_neto)
        
        turbinas_adecuadas = []
        
        for nombre, specs in self.turbinas.items():
            # Verificar rangos de salto y caudal
            salto_ok = specs['salto_min'] <= salto_neto <= specs['salto_max']
            caudal_ok = specs['caudal_min'] <= caudal <= specs['caudal_max']
            ns_ok = specs['velocidad_especifica_min'] <= ns <= specs['velocidad_especifica_max']
            
            # Calcular puntuación de idoneidad
            puntuacion = 0
            if salto_ok:
                puntuacion += 40
            if caudal_ok:
                puntuacion += 40
            if ns_ok:
                puntuacion += 20
            
            if puntuacion > 0:
                turbinas_adecuadas.append({
                    'tipo': nombre,
                    'puntuacion': puntuacion,
                    'eficiencia': specs['eficiencia'],
                    'descripcion': specs['descripcion'],
                    'ns': ns,
                    'salto_ok': salto_ok,
                    'caudal_ok': caudal_ok,
                    'ns_ok': ns_ok
                })
        
        # Ordenar por puntuación
        turbinas_adecuadas.sort(key=lambda x: x['puntuacion'], reverse=True)
        
        return turbinas_adecuadas
    
    def calcular_dimensiones_rodete(self, tipo_turbina, salto_neto, caudal):
        """Calcula dimensiones aproximadas del rodete"""
        if tipo_turbina == 'Pelton':
            # Diámetro del rodete Pelton
            velocidad_chorro = 0.98 * np.sqrt(2 * 9.81 * salto_neto)
            diametro_rodete = velocidad_chorro / (np.pi * 0.45)  # Velocidad periférica ~45% de velocidad chorro
            diametro_inyector = np.sqrt(4 * caudal / (np.pi * velocidad_chorro))
            
            return {
                'diametro_rodete': diametro_rodete,
                'diametro_inyector': diametro_inyector,
                'velocidad_chorro': velocidad_chorro,
                'numero_inyectores': max(1, int(caudal / 2))
            }
        
        elif tipo_turbina == 'Francis':
            # Diámetro del rodete Francis
            velocidad_periferica = 0.7 * np.sqrt(2 * 9.81 * salto_neto)
            rpm = self.estimar_rpm(salto_neto)
            diametro_rodete = (60 * velocidad_periferica) / (np.pi * rpm)
            
            return {
                'diametro_rodete': diametro_rodete,
                'rpm': rpm,
                'velocidad_periferica': velocidad_periferica,
                'altura_rodete': diametro_rodete * 0.4
            }
        
        elif tipo_turbina == 'Kaplan':
            # Diámetro del rodete Kaplan
            velocidad_periferica = 0.6 * np.sqrt(2 * 9.81 * salto_neto)
            rpm = self.estimar_rpm(salto_neto)
            diametro_rodete = (60 * velocidad_periferica) / (np.pi * rpm)
            
            return {
                'diametro_rodete': diametro_rodete,
                'rpm': rpm,
                'velocidad_periferica': velocidad_periferica,
                'numero_alabes': 4 if diametro_rodete < 2 else 6
            }
        
        return {}
    
    def calcular_curva_eficiencia(self, tipo_turbina, caudal_nominal):
        """Genera curva de eficiencia vs caudal"""
        caudales_pct = np.linspace(20, 120, 50)
        
        if tipo_turbina == 'Pelton':
            # Pelton mantiene buena eficiencia en amplio rango
            eficiencias = 0.85 * (1 - 0.15 * ((caudales_pct - 100) / 100) ** 2)
        elif tipo_turbina == 'Francis':
            # Francis tiene pico de eficiencia más definido
            eficiencias = 0.90 * (1 - 0.25 * ((caudales_pct - 100) / 100) ** 2)
        elif tipo_turbina == 'Kaplan':
            # Kaplan mantiene eficiencia con álabes ajustables
            eficiencias = 0.88 * (1 - 0.10 * ((caudales_pct - 100) / 100) ** 2)
        else:
            eficiencias = 0.80 * (1 - 0.20 * ((caudales_pct - 100) / 100) ** 2)
        
        # Limitar eficiencias
        eficiencias = np.clip(eficiencias, 0.3, 0.95)
        
        return caudales_pct, eficiencias

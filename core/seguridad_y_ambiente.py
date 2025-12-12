
class SeguridadAmbienteManager:
    def __init__(self):
        pass

    def evaluar_impacto_ambiental(self, caudal_ecologico_pct, area_inundada_ha, poblacion_afectada):
        """
        Evaluación preliminar simplificada de impacto ambiental.
        """
        nivel_impacto = "Bajo"
        puntuacion = 0
        
        # Criterio 1: Caudal Ecológico
        if caudal_ecologico_pct < 10:
            puntuacion += 3
        elif caudal_ecologico_pct < 20:
            puntuacion += 1
            
        # Criterio 2: Area inundada
        if area_inundada_ha > 100:
            puntuacion += 3
        elif area_inundada_ha > 10:
            puntuacion += 2
        
        # Criterio 3: Población
        if poblacion_afectada > 0:
            puntuacion += 5
            
        if puntuacion >= 6:
            nivel_impacto = "Alto (Requiere EIA detallado completo)"
        elif puntuacion >= 3:
            nivel_impacto = "Medio (Requiere Plan de Manejo)"
            
        return {
            'Nivel_Impacto': nivel_impacto,
            'Puntuacion': puntuacion,
            'Recomendaciones': self._get_recomendaciones(nivel_impacto)
        }
    
    def _get_recomendaciones(self, nivel):
        if "Alto" in nivel:
            return ["Realizar censo poblacional completo", "Estudio de de biodiversidad detallado", "Plan de reasentamiento"]
        elif "Medio" in nivel:
            return ["Monitoreo de calidad de agua", "Plan de reforestación compensatoria"]
        else:
            return ["Cumplimiento normativa estándar"]

    def dimensionar_vertedero(self, caudal_crecida_m3s, longitud_cresta_m):
        """
        Dimensionamiento hidráulico del vertedero (fórmula de Francis).
        Q = C * L * H^(3/2)
        """
        C = 2.0 # Coeficiente vertedero perfil Creager aproximado
        
        # Despejamos H (carga sobre vertedero)
        # H = (Q / (C*L))^(2/3)
        carga_h = (caudal_crecida_m3s / (C * longitud_cresta_m)) ** (2/3)
        
        return {
            'Carga_H_sobre_vertedero': round(carga_h, 2),
            'Capacidad_Descarga': caudal_crecida_m3s,
            'Tipo': 'Perfil Creager/Ogee (Recomendado)'
        }

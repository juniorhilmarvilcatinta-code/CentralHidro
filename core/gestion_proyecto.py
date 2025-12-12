
from datetime import datetime, timedelta

class GestionProyecto:
    def __init__(self):
        pass

    def generar_cronograma_fases(self, fecha_inicio_str):
        """
        Genera un cronograma preliminar de fases estándar.
        """
        try:
            inicio = datetime.strptime(fecha_inicio_str, "%Y-%m-%d")
        except:
            inicio = datetime.now()
            
        fases = []
        
        # Fase 1: Estudios (6 meses)
        f1_end = inicio + timedelta(days=180)
        fases.append({"Fase": "1. Estudios de Factibilidad y Permisos", "Inicio": inicio.strftime("%Y-%m-%d"), "Fin": f1_end.strftime("%Y-%m-%d")})
        
        # Fase 2: Diseño Detallado (4 meses)
        f2_start = f1_end
        f2_end = f2_start + timedelta(days=120)
        fases.append({"Fase": "2. Ingeniería de Detalle", "Inicio": f2_start.strftime("%Y-%m-%d"), "Fin": f2_end.strftime("%Y-%m-%d")})
        
        # Fase 3: Adquisiciones (3 meses - traslape)
        f3_start = f2_start + timedelta(days=60)
        f3_end = f3_start + timedelta(days=90)
        fases.append({"Fase": "3. Adquisición de Equipos Mayores", "Inicio": f3_start.strftime("%Y-%m-%d"), "Fin": f3_end.strftime("%Y-%m-%d")})
        
        # Fase 4: Construcción Civil (12 meses)
        f4_start = f2_end
        f4_end = f4_start + timedelta(days=365)
        fases.append({"Fase": "4. Obra Civil (Presa/Casa Máq)", "Inicio": f4_start.strftime("%Y-%m-%d"), "Fin": f4_end.strftime("%Y-%m-%d")})
        
        # Fase 5: Montaje Electromecánico (4 meses)
        f5_start = f4_end - timedelta(days=60)
        f5_end = f5_start + timedelta(days=120)
        fases.append({"Fase": "5. Montaje Turbina/Generador", "Inicio": f5_start.strftime("%Y-%m-%d"), "Fin": f5_end.strftime("%Y-%m-%d")})
        
        # Fase 6: Pruebas y Comisionamiento (2 meses)
        f6_start = f5_end
        f6_end = f6_start + timedelta(days=60)
        fases.append({"Fase": "6. Puesta en Marcha", "Inicio": f6_start.strftime("%Y-%m-%d"), "Fin": f6_end.strftime("%Y-%m-%d")})
        
        return fases

    def estimar_costos_capex(self, potencia_mw):
        """
        Estimación paramétrica muy gruesa de CAPEX.
        Costo promedio mundial pequeña hidro: $1500 - $3000 USD/kW
        """
        costo_unitario = 2000 # USD/kW
        capex_total = potencia_mw * 1000 * costo_unitario
        
        # Desglose aproximado
        desglose = {
            "Obra Civil (45%)": capex_total * 0.45,
            "Equipamiento Electromecánico (35%)": capex_total * 0.35,
            "Estudios e Ingeniería (10%)": capex_total * 0.10,
            "Permisos y Gestión (5%)": capex_total * 0.05,
            "Imprevistos (5%)": capex_total * 0.05,
            "TOTAL_USD": capex_total
        }
        return desglose

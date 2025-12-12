
import json
from .models import HydroSystem, SolarSystem, WindSystem
from .metrics import FinancialAnalyzer, EmissionAnalyzer
from datetime import datetime

class VirtualAnalyzerEngine:
    def __init__(self):
        self.results = {}

    def run_analysis(self, inputs):
        """
        Ejecuta el análisis completo del "Analizador Virtual de Energía"
        inputs: dict con estructura definida en GUI
        """
        
        # 1. Análisis Energético
        tech_type = inputs.get('tecnologia', 'hidro')
        prod_results = {}
        
        if tech_type == 'hidro':
            sys = HydroSystem(
                caudal_diseno=inputs.get('caudal', 0),
                salto_neto=inputs.get('salto', 0),
                eficiencia=inputs.get('eficiencia', 0.9)
            )
            prod_results = sys.calcular_produccion()
            
        elif tech_type == 'solar':
            sys = SolarSystem(
                area_paneles=inputs.get('area', 100),
                irradiancia_promedio=inputs.get('irradiancia', 5.0), # kWh/m2/day
                eficiencia_panel=inputs.get('eficiencia_panel', 0.20)
            )
            prod_results = sys.calcular_produccion()

        elif tech_type == 'eolica':
            sys = WindSystem(
                num_turbinas=int(inputs.get('num_turbinas', 1)),
                diametro=inputs.get('diametro_rotor', 50),
                velocidad_viento=inputs.get('viento', 6.0)
            )
            prod_results = sys.calcular_produccion()
            
        energy_mwh = prod_results.get('energia_anual_mwh', 0)
        
        # 2. Análisis Económico
        fin_params = {
            'inversion_total': inputs.get('inversion', 0),
            'costos_om_anual': inputs.get('costos_om', 0),
            'ingresos_anuales': energy_mwh * inputs.get('precio_energia', 100), # Precio $/MWh
            'tasa_descuento': inputs.get('tasa_descuento', 0.10) / 100,
            'vida_util': inputs.get('vida_util', 25)
        }
        
        fin_analyzer = FinancialAnalyzer(fin_params)
        fin_results = fin_analyzer.calcular_indicadores()
        
        # 3. Análisis Ambiental
        emm_analyzer = EmissionAnalyzer()
        env_results = emm_analyzer.calcular_reduccion(energy_mwh)
        
        # 4. Consolidar Informe JSON
        report = {
            "meta": {
                "fecha": datetime.now().isoformat(),
                "proyecto": inputs.get("nombre_proyecto", "Sin Nombre"),
                "ubicacion": inputs.get("ubicacion", "Desconocida"),
                "tipo_instalacion": inputs.get("tipo_instalacion", "Generica")
            },
            "energia": {
                "tecnologia": tech_type,
                "resultados": prod_results
            },
            "financiero": fin_results,
            "ambiental": env_results,
            "inputs_resumen": inputs
        }
        
        return report

    def export_json(self, report, filepath):
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=4, ensure_ascii=False)

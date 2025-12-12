"""
Gestor de Proyectos - Guardar y cargar proyectos completos
Similar a RETScreen para mantener todos los datos del proyecto
"""
import json
import pickle
from datetime import datetime
import os

class ProyectoManager:
    def __init__(self):
        self.proyecto_actual = {
            'info_general': {},
            'caudales': {},
            'hidraulica': {},
            'turbina': {},
            'componentes': {},
            'economico': {},
            'economico': {},
            'resultados': {},
            # NUEVAS SECCIONES INTEGRALES
            'civil': {},
            'electromecanica': {},
            'gestion': {},
            'metadata': {}
        }
    
    def nuevo_proyecto(self, nombre, ubicacion, responsable=""):
        """Crea un nuevo proyecto"""
        self.proyecto_actual = {
            'info_general': {
                'nombre': nombre,
                'ubicacion': ubicacion,
                'responsable': responsable,
                'fecha_creacion': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'fecha_modificacion': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'version': '1.0'
            },
            'caudales': {
                'mensuales': [],
                'curva_duracion': [],
                'estadisticas': {},
                'caudal_diseno': 0
            },
            'hidraulica': {
                'nivel_embalse': 0,
                'nivel_descarga': 0,
                'longitud_tuberia': 0,
                'diametro_tuberia': 0,
                'rugosidad': 0,
                'coef_perdidas': 0,
                'salto_bruto': 0,
                'salto_neto': 0,
                'perdidas_totales': 0,
                'potencia_hidraulica': 0,
                'potencia_turbina': 0,
                'potencia_electrica': 0
            },
            'turbina': {
                'tipo': '',
                'eficiencia': 0,
                'rpm': 0,
                'ns': 0,
                'diametro_rodete': 0,
                'numero_unidades': 1
            },
            'componentes': {
                'presa': {},
                'toma': {},
                'tuberia': {},
                'casa_maquinas': {}
            },
            'economico': {
                'inversion_total': 0,
                'costos_om': 0,
                'precio_energia': 0,
                'vida_util': 0,
                'tasa_descuento': 0,
                'van': 0,
                'tir': 0,
                'payback': 0
            },
            'resultados': {
                'energia_anual': 0,
                'factor_planta': 0,
                'horas_equivalentes': 0,
                'co2_evitado': 0
            },
            # --- SECCIONES INTEGRALES (Nuevas) ---
            'civil': {
                'geotecnia': {},
                'presa': {},
                'tuberia': {}
            },
            'electromecanica': {
                'generador': {},
                'transformador': {}
            },
            'gestion': {
                'ambiental': {},
                'seguridad': {},
                'cronograma': {},
                'capex': {}
            },
            'metadata': {
                'version_software': '1.0',
                'ultima_modificacion': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        }
        return True
    
    def guardar_proyecto(self, filepath):
        """Guarda el proyecto en formato JSON"""
        try:
            self.proyecto_actual['metadata']['ultima_modificacion'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(self.proyecto_actual, f, indent=4, ensure_ascii=False)
            
            return True, "Proyecto guardado exitosamente"
        except Exception as e:
            return False, f"Error al guardar: {str(e)}"
    
    def cargar_proyecto(self, filepath):
        """Carga un proyecto desde archivo JSON"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                self.proyecto_actual = json.load(f)
            
            return True, "Proyecto cargado exitosamente"
        except Exception as e:
            return False, f"Error al cargar: {str(e)}"
    
    def exportar_resumen(self, filepath):
        """Exporta un resumen del proyecto en texto"""
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self._generar_resumen_texto())
            return True, "Resumen exportado exitosamente"
        except Exception as e:
            return False, f"Error al exportar: {str(e)}"
    
    def _generar_resumen_texto(self):
        """Genera resumen en formato texto"""
        p = self.proyecto_actual
        
        resumen = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    RESUMEN DEL PROYECTO HIDROELÉCTRICO                       ║
╚══════════════════════════════════════════════════════════════════════════════╝

INFORMACIÓN GENERAL
═══════════════════════════════════════════════════════════════════════════════
Nombre del Proyecto:      {p['info_general'].get('nombre', 'N/A')}
Ubicación:                {p['info_general'].get('ubicacion', 'N/A')}
Responsable:              {p['info_general'].get('responsable', 'N/A')}
Fecha de Creación:        {p['info_general'].get('fecha_creacion', 'N/A')}
Última Modificación:      {p['metadata'].get('ultima_modificacion', 'N/A')}

PARÁMETROS HIDRÁULICOS
═══════════════════════════════════════════════════════════════════════════════
Salto Bruto:              {p['hidraulica'].get('salto_bruto', 0):.2f} m
Salto Neto:               {p['hidraulica'].get('salto_neto', 0):.2f} m
Caudal de Diseño:         {p['caudales'].get('caudal_diseno', 0):.2f} m³/s
Pérdidas Totales:         {p['hidraulica'].get('perdidas_totales', 0):.2f} m

POTENCIA Y ENERGÍA
═══════════════════════════════════════════════════════════════════════════════
Potencia Instalada:       {p['hidraulica'].get('potencia_electrica', 0):.2f} kW
Energía Anual:            {p['resultados'].get('energia_anual', 0):.2f} MWh/año
Factor de Planta:         {p['resultados'].get('factor_planta', 0):.1f}%

TURBINA
═══════════════════════════════════════════════════════════════════════════════
Tipo:                     {p['turbina'].get('tipo', 'N/A')}
Número de Unidades:       {p['turbina'].get('numero_unidades', 1)}
Eficiencia:               {p['turbina'].get('eficiencia', 0)*100:.1f}%

ANÁLISIS ECONÓMICO
═══════════════════════════════════════════════════════════════════════════════
Inversión Total:          ${p['economico'].get('inversion_total', 0):,.2f} USD
VAN:                      ${p['economico'].get('van', 0):,.2f} USD
TIR:                      {p['economico'].get('tir', 0):.2f}%
Periodo de Retorno:       {p['economico'].get('payback', 0):.1f} años

IMPACTO AMBIENTAL
═══════════════════════════════════════════════════════════════════════════════
CO₂ Evitado Anual:        {p['resultados'].get('co2_evitado', 0):.2f} ton/año

═══════════════════════════════════════════════════════════════════════════════
Generado por: Sistema de Diseño de Centrales Hidroeléctricas v1.0
        """
        return resumen
    
    def actualizar_seccion(self, seccion, datos):
        """Actualiza una sección específica del proyecto"""
        if seccion in self.proyecto_actual:
            self.proyecto_actual[seccion].update(datos)
            self.proyecto_actual['metadata']['ultima_modificacion'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            return True
        return False
    
    def obtener_seccion(self, seccion):
        """Obtiene datos de una sección"""
        return self.proyecto_actual.get(seccion, {})
    
    def validar_proyecto(self):
        """Valida que el proyecto tenga datos mínimos"""
        errores = []
        advertencias = []
        
        # Validar información general
        if not self.proyecto_actual['info_general'].get('nombre'):
            errores.append("Falta nombre del proyecto")
        
        # Validar caudales
        if not self.proyecto_actual['caudales'].get('mensuales'):
            advertencias.append("No hay datos de caudales")
        
        # Validar hidráulica
        if self.proyecto_actual['hidraulica'].get('salto_neto', 0) <= 0:
            advertencias.append("Salto neto no calculado")
        
        # Validar turbina
        if not self.proyecto_actual['turbina'].get('tipo'):
            advertencias.append("No se ha seleccionado turbina")
        
        return {
            'valido': len(errores) == 0,
            'errores': errores,
            'advertencias': advertencias
        }
    
    def calcular_co2_evitado(self, energia_anual_mwh):
        """Calcula CO2 evitado comparado con generación térmica"""
        # Factor de emisión típico: 0.5 ton CO2/MWh (mix energético)
        factor_emision = 0.5
        co2_evitado = energia_anual_mwh * factor_emision
        self.proyecto_actual['resultados']['co2_evitado'] = co2_evitado
        return co2_evitado
    
    def listar_proyectos_recientes(self, directorio="proyectos"):
        """Lista proyectos guardados recientemente"""
        if not os.path.exists(directorio):
            return []
        
        proyectos = []
        for archivo in os.listdir(directorio):
            if archivo.endswith('.json'):
                filepath = os.path.join(directorio, archivo)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        proyectos.append({
                            'archivo': archivo,
                            'nombre': data['info_general'].get('nombre', 'Sin nombre'),
                            'fecha': data['metadata'].get('ultima_modificacion', 'N/A'),
                            'ruta': filepath
                        })
                except:
                    pass
        
        # Ordenar por fecha
        proyectos.sort(key=lambda x: x['fecha'], reverse=True)
        return proyectos[:10]  # Últimos 10

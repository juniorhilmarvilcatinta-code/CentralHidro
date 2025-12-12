
import numpy as np

class ElectromecanicaCalculator:
    def __init__(self):
        pass

    def dimensionar_generador(self, potencia_turbina_kw, rpm, factor_potencia=0.85):
        """
        Dimensiona el generador síncrono.
        potencia_turbina_kw: Potencia mecánica en el eje
        rpm: Velocidad de rotación
        """
        # Eficiencia típica del generador (95-97%)
        eficiencia_gen = 0.96
        potencia_electrica_activa_kw = potencia_turbina_kw * eficiencia_gen
        
        # Potencia aparente (kVA)
        potencia_aparente_kva = potencia_electrica_activa_kw / factor_potencia
        
        # Número de polos
        # Frecuencia f = (P * N) / 120 -> P = 120 * f / N
        frecuencia = 60 # Hz (Standard en gran parte de América, configurar a 50 si necesario)
        polos_calc = (120 * frecuencia) / rpm
        # Ajustar a par entero más cercano
        polos = round(polos_calc / 2) * 2
        
        # Recalcular RPM exacta síncrona
        rpm_sincrona = (120 * frecuencia) / polos
        
        return {
            'Potencia_Activa_kW': round(potencia_electrica_activa_kw, 2),
            'Potencia_Aparente_kVA': round(potencia_aparente_kva, 2),
            'Polos': int(polos),
            'RPM_Sincrona': rpm_sincrona,
            'Corriente_Salida_A_480V': round((potencia_aparente_kva * 1000) / (1.732 * 480), 2) # Ejemplo para baja tensión
        }

    def seleccionar_transformador(self, potencia_generacion_kva):
        """
        Selecciona capacidad de transformador estandar.
        """
        # Margen de seguridad 10%
        potencia_req = potencia_generacion_kva * 1.1
        
        standards_kva = [50, 75, 100, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 5000]
        
        seleccion = min([t for t in standards_kva if t >= potencia_req], default=standards_kva[-1])
        
        return {
            'Potencia_Requerida_kVA': round(potencia_req, 2),
            'Transformador_Std_kVA': seleccion
        }

    def protecciones_electricas(self):
        """Retorna lista de protecciones ANSI recomendadas"""
        return [
            "50/51 - Sobrecorriente instantánea/temporizada",
            "59/27 - Sobretensión/Subtensión",
            "81O/U - Sobrefrecuencia/Subfrecuencia",
            "32 - Potencia inversa (motorización)",
            "40 - Pérdida de excitación",
            "87 - Diferencial de generador (para >1MW)"
        ]

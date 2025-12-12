"""
Sistema de Tooltips para el Sistema de Centrales Hidroeléctricas
Proporciona ayuda contextual en toda la aplicación
"""

import tkinter as tk
from tkinter import ttk

class ToolTip:
    """Clase para crear tooltips informativos"""
    
    def __init__(self, widget, text, delay=500):
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tooltip_window = None
        self.id_after = None
        
        self.widget.bind("<Enter>", self.on_enter)
        self.widget.bind("<Leave>", self.on_leave)
        self.widget.bind("<Button>", self.on_leave)
    
    def on_enter(self, event=None):
        """Muestra el tooltip después del delay"""
        self.schedule_tooltip()
    
    def on_leave(self, event=None):
        """Oculta el tooltip"""
        self.cancel_tooltip()
        self.hide_tooltip()
    
    def schedule_tooltip(self):
        """Programa la aparición del tooltip"""
        self.cancel_tooltip()
        self.id_after = self.widget.after(self.delay, self.show_tooltip)
    
    def cancel_tooltip(self):
        """Cancela el tooltip programado"""
        if self.id_after:
            self.widget.after_cancel(self.id_after)
            self.id_after = None
    
    def show_tooltip(self):
        """Muestra el tooltip"""
        if self.tooltip_window:
            return
        
        # Obtener posición del widget
        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5
        
        # Crear ventana del tooltip
        self.tooltip_window = tk.Toplevel(self.widget)
        self.tooltip_window.wm_overrideredirect(True)
        self.tooltip_window.wm_geometry(f"+{x}+{y}")
        
        # Crear contenido
        frame = ttk.Frame(self.tooltip_window, relief='solid', borderwidth=1)
        frame.pack()
        
        label = ttk.Label(
            frame,
            text=self.text,
            justify='left',
            background="#ffffe0",
            foreground="#000000",
            relief='flat',
            padding=(8, 4)
        )
        label.pack()
    
    def hide_tooltip(self):
        """Oculta el tooltip"""
        if self.tooltip_window:
            self.tooltip_window.destroy()
            self.tooltip_window = None


class TooltipManager:
    """Gestor centralizado de tooltips para toda la aplicación"""
    
    # Diccionario de tooltips por categoría
    TOOLTIPS = {
        # Caudales
        'caudal_max': 'Caudal máximo registrado en el río (m³/s)',
        'caudal_min': 'Caudal mínimo registrado en el río (m³/s)',
        'caudal_medio': 'Caudal promedio anual del río (m³/s)',
        'caudal_diseno': 'Caudal para el cual se diseña la turbina (m³/s)\nGeneralmente entre Q50 y Q95',
        'caudal_ecologico': 'Caudal mínimo que debe mantenerse en el río\npara preservar el ecosistema (m³/s)',
        
        # Hidráulica
        'salto_bruto': 'Diferencia de elevación entre la toma\ny la casa de máquinas (m)',
        'longitud_tuberia': 'Longitud total de la tubería de presión (m)',
        'diametro_tuberia': 'Diámetro interno de la tubería (m)\nRango típico: 0.5 - 3.0 m',
        'rugosidad': 'Rugosidad absoluta del material de la tubería (mm)\nAcero: 0.05, Concreto: 0.3-3.0, PEAD: 0.007',
        'coef_perdidas': 'Coeficiente de pérdidas singulares\n(codos, válvulas, bifurcaciones)\nRango típico: 2.0 - 5.0',
        
        # Turbina
        'tipo_turbina': 'Pelton: Alto salto (>200m)\nFrancis: Medio salto (50-400m)\nKaplan: Bajo salto (<50m)\nTurgo: Medio-alto salto (50-250m)',
        'eficiencia': 'Eficiencia de la turbina (%)\nPelton: 85-92%, Francis: 88-94%, Kaplan: 88-93%',
        'numero_unidades': 'Número de turbinas en paralelo\nMás unidades = Mayor disponibilidad',
        
        # Económico
        'precio_energia': 'Precio de venta de la energía (USD/kWh)\nRango típico: 0.05 - 0.15',
        'tasa_descuento': 'Tasa de descuento para cálculo del VAN (%)\nRango típico: 8 - 12%',
        'vida_util': 'Vida útil del proyecto (años)\nTípico: 25-50 años',
        'costo_om': 'Costo anual de operación y mantenimiento\nTípico: 2-3% de la inversión inicial',
        
        # Producción
        'factor_planta': 'Porcentaje del tiempo que la central\ngenera a potencia nominal (%)\nRango típico: 40-80%',
        'horas_mantenimiento': 'Horas anuales de parada por mantenimiento\nTípico: 200-500 horas/año',
        'disponibilidad': 'Porcentaje del tiempo que la central\nestá disponible para operar (%)\nObjetivo: >95%',
        
        # Optimización
        'optimizar_diametro': 'Encuentra el diámetro de tubería que\nmaximiza el VAN del proyecto',
        'optimizar_completo': 'Optimiza número de unidades y diámetro\npara maximizar la rentabilidad',
        'precio_minimo': 'Calcula el precio mínimo de venta\npara alcanzar la TIR objetivo',
        'recomendaciones': 'Analiza la configuración actual y\nsugiere mejoras específicas',
    }
    
    @classmethod
    def add_tooltip(cls, widget, key, delay=500):
        """
        Agrega un tooltip a un widget usando una clave predefinida
        
        Args:
            widget: Widget de tkinter
            key: Clave del tooltip en el diccionario
            delay: Tiempo de espera antes de mostrar (ms)
        """
        if key in cls.TOOLTIPS:
            return ToolTip(widget, cls.TOOLTIPS[key], delay)
        return None
    
    @classmethod
    def add_custom_tooltip(cls, widget, text, delay=500):
        """
        Agrega un tooltip personalizado a un widget
        
        Args:
            widget: Widget de tkinter
            text: Texto del tooltip
            delay: Tiempo de espera antes de mostrar (ms)
        """
        return ToolTip(widget, text, delay)


# Función de conveniencia para agregar tooltips fácilmente
def agregar_tooltip(widget, key_o_texto, delay=500):
    """
    Función de conveniencia para agregar tooltips
    
    Args:
        widget: Widget de tkinter
        key_o_texto: Clave del diccionario o texto personalizado
        delay: Tiempo de espera antes de mostrar (ms)
    
    Returns:
        Instancia de ToolTip
    """
    if key_o_texto in TooltipManager.TOOLTIPS:
        return TooltipManager.add_tooltip(widget, key_o_texto, delay)
    else:
        return TooltipManager.add_custom_tooltip(widget, key_o_texto, delay)

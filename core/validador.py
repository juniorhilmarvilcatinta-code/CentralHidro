"""
Validador en Tiempo Real
Valida datos mientras el usuario los ingresa
"""
import re

class Validador:
    """Clase para validación de datos en tiempo real"""
    
    @staticmethod
    def validar_numero(valor, min_val=None, max_val=None):
        """Valida que sea un número dentro de rango"""
        try:
            num = float(valor)
            if min_val is not None and num < min_val:
                return False, f"Valor debe ser ≥ {min_val}"
            if max_val is not None and num > max_val:
                return False, f"Valor debe ser ≤ {max_val}"
            return True, "✓"
        except ValueError:
            return False, "Debe ser un número"
    
    @staticmethod
    def validar_caudal(valor):
        """Valida caudal (0.01 - 10000 m³/s)"""
        valido, msg = Validador.validar_numero(valor, 0.01, 10000)
        if not valido:
            return valido, msg
        
        caudal = float(valor)
        if caudal < 0.1:
            return True, "⚠️ Caudal muy bajo"
        elif caudal > 1000:
            return True, "⚠️ Caudal muy alto"
        return True, "✓ Válido"
    
    @staticmethod
    def validar_salto(valor):
        """Valida salto neto (1 - 2000 m)"""
        valido, msg = Validador.validar_numero(valor, 1, 2000)
        if not valido:
            return valido, msg
        
        salto = float(valor)
        if salto < 5:
            return True, "⚠️ Salto muy bajo"
        elif salto > 1500:
            return True, "⚠️ Salto muy alto"
        elif salto < 50:
            return True, "💡 Considere Kaplan"
        elif salto > 300:
            return True, "💡 Considere Pelton"
        else:
            return True, "💡 Considere Francis"
    
    @staticmethod
    def validar_diametro(valor):
        """Valida diámetro de tubería (0.1 - 10 m)"""
        valido, msg = Validador.validar_numero(valor, 0.1, 10)
        if not valido:
            return valido, msg
        
        diametro = float(valor)
        if diametro < 0.3:
            return True, "⚠️ Diámetro pequeño"
        elif diametro > 5:
            return True, "⚠️ Diámetro grande"
        return True, "✓ Válido"
    
    @staticmethod
    def validar_velocidad(velocidad):
        """Valida velocidad en tubería"""
        if velocidad < 0.6:
            return False, "⚠️ Muy baja (sedimentación)"
        elif velocidad > 6:
            return False, "⚠️ Muy alta (erosión)"
        elif velocidad > 5:
            return True, "⚠️ Alta, verificar"
        return True, "✓ Óptima (3-5 m/s)"
    
    @staticmethod
    def validar_eficiencia(valor):
        """Valida eficiencia (0-100%)"""
        valido, msg = Validador.validar_numero(valor, 0, 100)
        if not valido:
            return valido, msg
        
        ef = float(valor)
        if ef < 50:
            return True, "⚠️ Eficiencia baja"
        elif ef > 95:
            return True, "⚠️ Eficiencia muy alta"
        return True, "✓ Válido"
    
    @staticmethod
    def validar_precio(valor):
        """Valida precio de energía (0.01 - 1 USD/kWh)"""
        valido, msg = Validador.validar_numero(valor, 0.01, 1)
        if not valido:
            return valido, msg
        
        precio = float(valor)
        if precio < 0.05:
            return True, "⚠️ Precio bajo"
        elif precio > 0.20:
            return True, "⚠️ Precio alto"
        return True, "✓ Típico"
    
    @staticmethod
    def validar_inversion(valor):
        """Valida inversión (> 0)"""
        valido, msg = Validador.validar_numero(valor, 1, None)
        if not valido:
            return valido, msg
        return True, "✓ Válido"
    
    @staticmethod
    def sugerir_turbina(salto, caudal):
        """Sugiere tipo de turbina según parámetros"""
        if salto > 300:
            return "💡 Pelton recomendada"
        elif salto > 50 and caudal < 50:
            return "💡 Francis recomendada"
        elif salto < 50 and caudal > 10:
            return "💡 Kaplan recomendada"
        elif salto > 50 and salto < 250:
            return "💡 Francis o Turgo"
        else:
            return "💡 Analizar opciones"
    
    @staticmethod
    def validar_proyecto_completo(datos):
        """Valida que el proyecto esté completo"""
        errores = []
        advertencias = []
        
        # Validar caudales
        if not datos.get('caudales', {}).get('caudal_diseno'):
            errores.append("Falta caudal de diseño")
        
        # Validar hidráulica
        salto = datos.get('hidraulica', {}).get('salto_neto', 0)
        if salto <= 0:
            errores.append("Falta calcular salto neto")
        elif salto < 2:
            errores.append("Salto neto muy bajo (< 2m)")
        
        # Validar turbina
        if not datos.get('turbina', {}).get('tipo'):
            advertencias.append("Falta seleccionar turbina")
        
        # Validar económico
        if datos.get('economico', {}).get('inversion_total', 0) <= 0:
            advertencias.append("Falta definir inversión")
        
        return {
            'valido': len(errores) == 0,
            'errores': errores,
            'advertencias': advertencias,
            'completitud': 100 - (len(errores) * 25 + len(advertencias) * 10)
        }


class ValidadorWidget:
    """Clase helper para agregar validación a widgets de Tkinter"""
    
    @staticmethod
    def agregar_validacion(entry, label_feedback, funcion_validacion):
        """
        Agrega validación en tiempo real a un Entry
        
        Args:
            entry: Widget Entry de tkinter
            label_feedback: Label para mostrar feedback
            funcion_validacion: Función que valida el valor
        """
        def on_change(*args):
            valor = entry.get()
            if not valor:
                label_feedback.config(text="", fg="gray")
                return
            
            valido, mensaje = funcion_validacion(valor)
            
            if valido:
                if "✓" in mensaje:
                    label_feedback.config(text=mensaje, fg="green")
                    entry.config(bg="white")
                elif "⚠️" in mensaje:
                    label_feedback.config(text=mensaje, fg="orange")
                    entry.config(bg="#fff3cd")
                elif "💡" in mensaje:
                    label_feedback.config(text=mensaje, fg="blue")
                    entry.config(bg="white")
            else:
                label_feedback.config(text=mensaje, fg="red")
                entry.config(bg="#f8d7da")
        
        # Vincular evento
        entry.bind('<KeyRelease>', on_change)
        
        return on_change
    
    @staticmethod
    def crear_entry_validado(parent, row, label_text, funcion_validacion, valor_inicial=""):
        """
        Crea un Entry con validación automática
        
        Returns:
            entry, label_feedback
        """
        import tkinter as tk
        from tkinter import ttk
        
        # Label
        ttk.Label(parent, text=label_text).grid(row=row, column=0, sticky='e', padx=5, pady=3)
        
        # Entry
        entry = ttk.Entry(parent, width=15)
        entry.grid(row=row, column=1, padx=5, pady=3)
        if valor_inicial:
            entry.insert(0, valor_inicial)
        
        # Label de feedback
        label_feedback = tk.Label(parent, text="", font=('Arial', 8))
        label_feedback.grid(row=row, column=2, sticky='w', padx=5)
        
        # Agregar validación
        ValidadorWidget.agregar_validacion(entry, label_feedback, funcion_validacion)
        
        return entry, label_feedback

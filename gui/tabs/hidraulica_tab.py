import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
from core.hidraulica_calculator import HidraulicaCalculator
from core.datos_compartidos import DatosCompartidos
from core.validador import Validador

class HidraulicaTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.calculator = HidraulicaCalculator()
        self.datos = DatosCompartidos()
        self.validador = Validador()
        self.setup_ui()
        
        # Agregar validación
        self.agregar_validaciones()
        
        # Cargar datos si existen
        self.cargar_datos_compartidos()
    
    def setup_ui(self):
        # Panel izquierdo - Entrada de datos
        left_frame = ttk.LabelFrame(self.frame, text="Parámetros Hidráulicos", padding=10)
        left_frame.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
        
        # Niveles
        ttk.Label(left_frame, text="NIVELES", font=('Arial', 10, 'bold')).grid(row=0, column=0, columnspan=2, pady=5)
        
        ttk.Label(left_frame, text="Nivel Embalse (m):").grid(row=1, column=0, sticky='e', padx=5, pady=3)
        self.nivel_embalse = ttk.Entry(left_frame, width=15)
        self.nivel_embalse.grid(row=1, column=1, padx=5, pady=3)
        self.nivel_embalse.insert(0, "100")
        
        ttk.Label(left_frame, text="Nivel Descarga (m):").grid(row=2, column=0, sticky='e', padx=5, pady=3)
        self.nivel_descarga = ttk.Entry(left_frame, width=15)
        self.nivel_descarga.grid(row=2, column=1, padx=5, pady=3)
        self.nivel_descarga.insert(0, "10")
        
        # Tubería
        ttk.Label(left_frame, text="TUBERÍA FORZADA", font=('Arial', 10, 'bold')).grid(row=3, column=0, columnspan=2, pady=(10,5))
        
        ttk.Label(left_frame, text="Longitud (m):").grid(row=4, column=0, sticky='e', padx=5, pady=3)
        self.longitud_tuberia = ttk.Entry(left_frame, width=15)
        self.longitud_tuberia.grid(row=4, column=1, padx=5, pady=3)
        self.longitud_tuberia.insert(0, "500")
        
        ttk.Label(left_frame, text="Diámetro (m):").grid(row=5, column=0, sticky='e', padx=5, pady=3)
        self.diametro_tuberia = ttk.Entry(left_frame, width=15)
        self.diametro_tuberia.grid(row=5, column=1, padx=5, pady=3)
        self.diametro_tuberia.insert(0, "1.2")
        
        ttk.Label(left_frame, text="Rugosidad (mm):").grid(row=6, column=0, sticky='e', padx=5, pady=3)
        self.rugosidad = ttk.Entry(left_frame, width=15)
        self.rugosidad.grid(row=6, column=1, padx=5, pady=3)
        self.rugosidad.insert(0, "0.15")
        
        # Caudal
        ttk.Label(left_frame, text="CAUDAL", font=('Arial', 10, 'bold')).grid(row=7, column=0, columnspan=2, pady=(10,5))
        
        ttk.Label(left_frame, text="Caudal Diseño (m³/s):").grid(row=8, column=0, sticky='e', padx=5, pady=3)
        self.caudal = ttk.Entry(left_frame, width=15)
        self.caudal.grid(row=8, column=1, padx=5, pady=3)
        self.caudal.insert(0, "10")
        
        # Pérdidas singulares
        ttk.Label(left_frame, text="PÉRDIDAS SINGULARES", font=('Arial', 10, 'bold')).grid(row=9, column=0, columnspan=2, pady=(10,5))
        
        ttk.Label(left_frame, text="Coef. Pérdidas (K):").grid(row=10, column=0, sticky='e', padx=5, pady=3)
        self.coef_perdidas = ttk.Entry(left_frame, width=15)
        self.coef_perdidas.grid(row=10, column=1, padx=5, pady=3)
        self.coef_perdidas.insert(0, "2.5")
        
        # Eficiencias
        ttk.Label(left_frame, text="EFICIENCIAS", font=('Arial', 10, 'bold')).grid(row=11, column=0, columnspan=2, pady=(10,5))
        
        ttk.Label(left_frame, text="Turbina (%):").grid(row=12, column=0, sticky='e', padx=5, pady=3)
        self.eficiencia_turbina = ttk.Entry(left_frame, width=15)
        self.eficiencia_turbina.grid(row=12, column=1, padx=5, pady=3)
        self.eficiencia_turbina.insert(0, "90")
        
        ttk.Label(left_frame, text="Generador (%):").grid(row=13, column=0, sticky='e', padx=5, pady=3)
        self.eficiencia_generador = ttk.Entry(left_frame, width=15)
        self.eficiencia_generador.grid(row=13, column=1, padx=5, pady=3)
        self.eficiencia_generador.insert(0, "96")
        
        # Botones
        btn_frame = ttk.Frame(left_frame)
        btn_frame.grid(row=14, column=0, columnspan=2, pady=15)
        
        ttk.Button(btn_frame, text="Calcular", command=self.calcular, style='Success.TButton').pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Dimensionar Tubería", command=self.dimensionar_tuberia, style='Success.TButton').pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar).pack(side='left', padx=5)
        
        # Panel derecho - Resultados y gráficas
        right_frame = ttk.LabelFrame(self.frame, text="Resultados", padding=10)
        right_frame.grid(row=0, column=1, sticky='nsew', padx=5, pady=5)
        
        # Texto de resultados
        self.result_text = tk.Text(right_frame, height=15, width=60, font=('Courier', 9))
        self.result_text.pack(fill='both', expand=True, pady=(0, 10))
        
        # Gráfica
        self.fig = Figure(figsize=(8, 5))
        self.canvas = FigureCanvasTkAgg(self.fig, master=right_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Configurar grid
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(0, weight=1)
    
    def cargar_datos_compartidos(self):
        """Carga datos desde el sistema compartido"""
        # Cargar caudal de diseño si existe
        caudal_diseno = self.datos.get('caudales', 'caudal_diseno')
        if caudal_diseno > 0:
            self.caudal.delete(0, tk.END)
            self.caudal.insert(0, str(caudal_diseno))
    
    def calcular(self):
        try:
            # Obtener valores
            nivel_emb = float(self.nivel_embalse.get())
            nivel_desc = float(self.nivel_descarga.get())
            longitud = float(self.longitud_tuberia.get())
            diametro = float(self.diametro_tuberia.get())
            rugosidad = float(self.rugosidad.get()) / 1000  # Convertir mm a m
            caudal = float(self.caudal.get())
            coef_perd = float(self.coef_perdidas.get())
            ef_turbina = float(self.eficiencia_turbina.get()) / 100
            ef_generador = float(self.eficiencia_generador.get()) / 100
            
            # Cálculos
            salto_bruto = self.calculator.calcular_salto_bruto(nivel_emb, nivel_desc)
            
            perdidas_friccion = self.calculator.calcular_perdidas_tuberia(
                longitud, diametro, caudal, rugosidad
            )
            
            velocidad = self.calculator.calcular_velocidad_tuberia(caudal, diametro)
            
            perdidas_singulares = self.calculator.calcular_perdidas_singulares(
                velocidad, coef_perd
            )
            
            perdidas_totales = perdidas_friccion + perdidas_singulares
            salto_neto = self.calculator.calcular_salto_neto(salto_bruto, perdidas_totales)
            
            potencia_hidraulica = self.calculator.calcular_potencia_hidraulica(caudal, salto_neto)
            potencia_turbina = self.calculator.calcular_potencia_turbina(caudal, salto_neto, ef_turbina)
            potencia_electrica = self.calculator.calcular_potencia_generador(potencia_turbina, ef_generador)
            
            golpe_ariete = self.calculator.calcular_golpe_ariete(velocidad, longitud, 5)
            
            # Guardar en datos compartidos
            self.datos.set_seccion('hidraulica', {
                'nivel_embalse': nivel_emb,
                'nivel_descarga': nivel_desc,
                'salto_bruto': salto_bruto,
                'salto_neto': salto_neto,
                'perdidas_totales': perdidas_totales,
                'longitud_tuberia': longitud,
                'diametro_tuberia': diametro,
                'velocidad_tuberia': velocidad,
                'caudal': caudal,
                'potencia_hidraulica': potencia_hidraulica,
                'potencia_turbina': potencia_turbina,
                'potencia_electrica': potencia_electrica,
                'eficiencia_turbina': ef_turbina,
                'eficiencia_generador': ef_generador
            })
            
            # Calcular resultados automáticos
            self.datos.calcular_resultados_automaticos()
            
            # Mostrar resultados
            self.mostrar_resultados(
                salto_bruto, salto_neto, perdidas_friccion, perdidas_singulares,
                perdidas_totales, velocidad, potencia_hidraulica, potencia_turbina,
                potencia_electrica, golpe_ariete
            )
            
            # Graficar
            self.graficar_resultados(salto_bruto, salto_neto, perdidas_friccion, 
                                    perdidas_singulares, potencia_hidraulica, 
                                    potencia_turbina, potencia_electrica)
            
            # Notificar éxito
            messagebox.showinfo("Éxito", "Cálculos completados. Datos compartidos con otras pestañas.")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error en el cálculo: {str(e)}")
    
    def mostrar_resultados(self, salto_bruto, salto_neto, perd_fric, perd_sing,
                          perd_total, velocidad, pot_hid, pot_turb, pot_elec, golpe):
        self.result_text.delete(1.0, tk.END)
        
        resultado = f"""
╔══════════════════════════════════════════════════════════════════╗
║           RESULTADOS DE CÁLCULOS HIDRÁULICOS                     ║
╚══════════════════════════════════════════════════════════════════╝

SALTOS:
  Salto Bruto:              {salto_bruto:.2f} m
  Salto Neto:               {salto_neto:.2f} m
  Pérdidas Totales:         {perd_total:.2f} m ({perd_total/salto_bruto*100:.1f}%)

PÉRDIDAS DE CARGA:
  Por Fricción:             {perd_fric:.2f} m
  Singulares:               {perd_sing:.2f} m

VELOCIDAD:
  Velocidad en Tubería:     {velocidad:.2f} m/s

POTENCIAS:
  Potencia Hidráulica:      {pot_hid:.2f} kW
  Potencia en Turbina:      {pot_turb:.2f} kW
  Potencia Eléctrica:       {pot_elec:.2f} kW ({pot_elec/1000:.2f} MW)

EFICIENCIA GLOBAL:          {pot_elec/pot_hid*100:.1f}%

GOLPE DE ARIETE:
  Sobrepresión:             {golpe:.2f} m
  Presión Máxima:           {salto_bruto + golpe:.2f} m
        """
        
        self.result_text.insert(1.0, resultado)
    
    def graficar_resultados(self, salto_bruto, salto_neto, perd_fric, perd_sing,
                           pot_hid, pot_turb, pot_elec):
        self.fig.clear()
        
        # Crear subplots
        ax1 = self.fig.add_subplot(1, 2, 1)
        ax2 = self.fig.add_subplot(1, 2, 2)
        
        # Gráfica 1: Distribución de saltos
        labels = ['Salto Neto', 'Pérd. Fricción', 'Pérd. Singulares']
        values = [salto_neto, perd_fric, perd_sing]
        colors = ['#2ecc71', '#e74c3c', '#e67e22']
        
        ax1.pie(values, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
        ax1.set_title('Distribución del Salto Bruto', fontweight='bold')
        
        # Gráfica 2: Flujo de potencia
        stages = ['Hidráulica', 'Turbina', 'Eléctrica']
        potencias = [pot_hid, pot_turb, pot_elec]
        colors_pot = ['#3498db', '#9b59b6', '#f39c12']
        
        bars = ax2.bar(stages, potencias, color=colors_pot, alpha=0.7)
        ax2.set_title('Flujo de Potencia', fontweight='bold')
        ax2.set_ylabel('Potencia (kW)')
        ax2.grid(True, alpha=0.3, axis='y')
        
        # Añadir valores en las barras
        for bar in bars:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.0f} kW',
                    ha='center', va='bottom', fontweight='bold')
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def dimensionar_tuberia(self):
        try:
            caudal = float(self.caudal.get())
            velocidad_max = 5.0  # m/s
            
            diametro = self.calculator.dimensionar_tuberia(caudal, velocidad_max)
            
            self.diametro_tuberia.delete(0, tk.END)
            self.diametro_tuberia.insert(0, str(diametro))
            
            messagebox.showinfo("Dimensionamiento", 
                              f"Diámetro recomendado: {diametro} m\n"
                              f"Velocidad máxima: {velocidad_max} m/s")
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese un caudal válido")
    
    def limpiar(self):
        self.result_text.delete(1.0, tk.END)
        self.fig.clear()
        self.canvas.draw()

    
    def agregar_validaciones(self):
        """Agrega validación en tiempo real a los campos"""
        # Crear labels de feedback
        self.feedback_labels = {}
        
        # Validar caudal
        label_caudal = tk.Label(self.frame, text="", font=('Arial', 8))
        self.feedback_labels['caudal'] = label_caudal
        
        def validar_caudal_field(*args):
            valor = self.caudal.get()
            if valor:
                valido, msg = self.validador.validar_caudal(valor)
                if "✓" in msg:
                    label_caudal.config(text=msg, fg="green")
                    self.caudal.config(background="white")
                elif "⚠️" in msg:
                    label_caudal.config(text=msg, fg="orange")
                    self.caudal.config(background="#fff3cd")
                else:
                    label_caudal.config(text=msg, fg="red")
                    self.caudal.config(background="#f8d7da")
        
        self.caudal.bind('<KeyRelease>', validar_caudal_field)
        
        # Validar diámetro
        label_diametro = tk.Label(self.frame, text="", font=('Arial', 8))
        self.feedback_labels['diametro'] = label_diametro
        
        def validar_diametro_field(*args):
            valor = self.diametro_tuberia.get()
            if valor:
                valido, msg = self.validador.validar_diametro(valor)
                if "✓" in msg:
                    label_diametro.config(text=msg, fg="green")
                    self.diametro_tuberia.config(background="white")
                elif "⚠️" in msg:
                    label_diametro.config(text=msg, fg="orange")
                    self.diametro_tuberia.config(background="#fff3cd")
                else:
                    label_diametro.config(text=msg, fg="red")
                    self.diametro_tuberia.config(background="#f8d7da")
        
        self.diametro_tuberia.bind('<KeyRelease>', validar_diametro_field)

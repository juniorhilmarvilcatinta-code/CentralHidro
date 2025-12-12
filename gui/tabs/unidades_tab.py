import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
from core.multiples_unidades import MultiplesUnidades
from core.datos_compartidos import DatosCompartidos

class UnidadesTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.multiples = MultiplesUnidades()
        self.datos = DatosCompartidos()
        self.setup_ui()
    
    def setup_ui(self):
        # Panel izquierdo - Parámetros
        left_frame = ttk.LabelFrame(self.frame, text="Configuración de Unidades", padding=10)
        left_frame.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
        
        ttk.Label(left_frame, text="PARÁMETROS", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, columnspan=2, pady=5
        )
        
        ttk.Label(left_frame, text="Caudal Total (m³/s):").grid(row=1, column=0, sticky='e', padx=5, pady=3)
        self.caudal_total = ttk.Entry(left_frame, width=15)
        self.caudal_total.grid(row=1, column=1, padx=5, pady=3)
        
        ttk.Label(left_frame, text="Salto Neto (m):").grid(row=2, column=0, sticky='e', padx=5, pady=3)
        self.salto_neto = ttk.Entry(left_frame, width=15)
        self.salto_neto.grid(row=2, column=1, padx=5, pady=3)
        
        ttk.Label(left_frame, text="Eficiencia Turbina (%):").grid(row=3, column=0, sticky='e', padx=5, pady=3)
        self.eficiencia_turbina = ttk.Entry(left_frame, width=15)
        self.eficiencia_turbina.grid(row=3, column=1, padx=5, pady=3)
        self.eficiencia_turbina.insert(0, "90")
        
        ttk.Label(left_frame, text="Eficiencia Generador (%):").grid(row=4, column=0, sticky='e', padx=5, pady=3)
        self.eficiencia_generador = ttk.Entry(left_frame, width=15)
        self.eficiencia_generador.grid(row=4, column=1, padx=5, pady=3)
        self.eficiencia_generador.insert(0, "96")
        
        ttk.Button(left_frame, text="Cargar Datos del Proyecto", 
                  command=self.cargar_datos).grid(row=5, column=0, columnspan=2, pady=10)
        
        ttk.Separator(left_frame, orient='horizontal').grid(row=6, column=0, columnspan=2, sticky='ew', pady=10)
        
        ttk.Label(left_frame, text="ANÁLISIS", font=('Arial', 10, 'bold')).grid(
            row=7, column=0, columnspan=2, pady=5
        )
        
        ttk.Button(left_frame, text="Comparar Configuraciones", 
                  command=self.comparar_configuraciones).grid(row=8, column=0, columnspan=2, pady=5)
        
        ttk.Button(left_frame, text="Recomendar Configuración", 
                  command=self.recomendar_configuracion).grid(row=9, column=0, columnspan=2, pady=5)
        
        ttk.Button(left_frame, text="Análisis de Mantenimiento", 
                  command=self.analizar_mantenimiento).grid(row=10, column=0, columnspan=2, pady=5)
        
        # Panel derecho - Resultados
        right_frame = ttk.LabelFrame(self.frame, text="Resultados", padding=10)
        right_frame.grid(row=0, column=1, sticky='nsew', padx=5, pady=5)
        
        # Texto de resultados
        self.result_text = tk.Text(right_frame, height=12, width=60, font=('Courier', 9))
        self.result_text.pack(fill='x', pady=(0, 10))
        
        # Gráficas
        self.fig = Figure(figsize=(10, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=right_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Configurar grid
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(0, weight=1)
    
    def cargar_datos(self):
        """Carga datos desde el sistema compartido"""
        caudal = self.datos.get('hidraulica', 'caudal')
        salto = self.datos.get('hidraulica', 'salto_neto')
        ef_turb = self.datos.get('hidraulica', 'eficiencia_turbina')
        ef_gen = self.datos.get('hidraulica', 'eficiencia_generador')
        
        if caudal > 0:
            self.caudal_total.delete(0, tk.END)
            self.caudal_total.insert(0, str(caudal))
        
        if salto > 0:
            self.salto_neto.delete(0, tk.END)
            self.salto_neto.insert(0, str(salto))
        
        if ef_turb > 0:
            self.eficiencia_turbina.delete(0, tk.END)
            self.eficiencia_turbina.insert(0, str(ef_turb * 100))
        
        if ef_gen > 0:
            self.eficiencia_generador.delete(0, tk.END)
            self.eficiencia_generador.insert(0, str(ef_gen * 100))
        
        if caudal > 0 and salto > 0:
            messagebox.showinfo("Éxito", "Datos cargados desde el proyecto")
    
    def comparar_configuraciones(self):
        try:
            caudal = float(self.caudal_total.get())
            salto = float(self.salto_neto.get())
            ef_turb = float(self.eficiencia_turbina.get()) / 100
            ef_gen = float(self.eficiencia_generador.get()) / 100
            
            configs = self.multiples.comparar_configuraciones(
                caudal, salto, ef_turb, ef_gen, max_unidades=4
            )
            
            # Mostrar resultados
            self.mostrar_comparacion(configs)
            
            # Graficar
            self.graficar_comparacion(configs)
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def mostrar_comparacion(self, configs):
        self.result_text.delete(1.0, tk.END)
        
        texto = """
╔══════════════════════════════════════════════════════════════════╗
║           COMPARACIÓN DE CONFIGURACIONES                         ║
╚══════════════════════════════════════════════════════════════════╝

"""
        
        for config in configs:
            texto += f"""
{'='*70}
CONFIGURACIÓN: {config['num_unidades']} UNIDAD{'ES' if config['num_unidades'] > 1 else ''}
{'='*70}

Caudal por Unidad:        {config['caudal_unitario']:.2f} m³/s
Potencia Unitaria:        {config['potencia_unitaria']:.2f} kW
Potencia Total:           {config['potencia_total']:.2f} kW ({config['potencia_total']/1000:.2f} MW)

Disponibilidad:           {config['disponibilidad']:.1f}%
Factor Utilización:       {config['factor_utilizacion']:.1f}%
Factor Planta Efectivo:   {config['factor_planta_efectivo']:.1f}%

Energía Anual:            {config['energia_anual']:,.2f} MWh/año

"""
        
        self.result_text.insert(1.0, texto)
    
    def graficar_comparacion(self, configs):
        self.fig.clear()
        
        # Crear subplots
        ax1 = self.fig.add_subplot(2, 2, 1)
        ax2 = self.fig.add_subplot(2, 2, 2)
        ax3 = self.fig.add_subplot(2, 2, 3)
        ax4 = self.fig.add_subplot(2, 2, 4)
        
        unidades = [c['num_unidades'] for c in configs]
        
        # Gráfica 1: Potencia total
        potencias = [c['potencia_total']/1000 for c in configs]
        ax1.bar(unidades, potencias, color='#3498db', alpha=0.7)
        ax1.set_title('Potencia Total', fontweight='bold')
        ax1.set_xlabel('Número de Unidades')
        ax1.set_ylabel('Potencia (MW)')
        ax1.grid(True, alpha=0.3, axis='y')
        
        # Gráfica 2: Energía anual
        energias = [c['energia_anual']/1000 for c in configs]
        ax2.bar(unidades, energias, color='#2ecc71', alpha=0.7)
        ax2.set_title('Energía Anual', fontweight='bold')
        ax2.set_xlabel('Número de Unidades')
        ax2.set_ylabel('Energía (GWh/año)')
        ax2.grid(True, alpha=0.3, axis='y')
        
        # Gráfica 3: Disponibilidad
        disponibilidades = [c['disponibilidad'] for c in configs]
        ax3.plot(unidades, disponibilidades, 'o-', color='#9b59b6', linewidth=2, markersize=8)
        ax3.set_title('Disponibilidad del Sistema', fontweight='bold')
        ax3.set_xlabel('Número de Unidades')
        ax3.set_ylabel('Disponibilidad (%)')
        ax3.grid(True, alpha=0.3)
        ax3.set_ylim(90, 100)
        
        # Gráfica 4: Factor de planta efectivo
        factores = [c['factor_planta_efectivo'] for c in configs]
        ax4.plot(unidades, factores, 's-', color='#e67e22', linewidth=2, markersize=8)
        ax4.set_title('Factor de Planta Efectivo', fontweight='bold')
        ax4.set_xlabel('Número de Unidades')
        ax4.set_ylabel('Factor de Planta (%)')
        ax4.grid(True, alpha=0.3)
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def recomendar_configuracion(self):
        try:
            caudal = float(self.caudal_total.get())
            salto = float(self.salto_neto.get())
            ef_turb = float(self.eficiencia_turbina.get()) / 100
            ef_gen = float(self.eficiencia_generador.get()) / 100
            
            resultado = self.multiples.recomendar_configuracion(
                caudal, salto, ef_turb, ef_gen
            )
            
            config = resultado['configuracion']
            razon = resultado['razon']
            
            # Guardar en datos compartidos
            self.datos.set('turbina', 'numero_unidades', config['num_unidades'])
            
            # Mostrar recomendación
            texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║           CONFIGURACIÓN RECOMENDADA                              ║
╚══════════════════════════════════════════════════════════════════╝

✅ RECOMENDACIÓN: {config['num_unidades']} UNIDAD{'ES' if config['num_unidades'] > 1 else ''}

RAZÓN:
{razon}

CARACTERÍSTICAS:
─────────────────
Caudal por Unidad:        {config['caudal_unitario']:.2f} m³/s
Potencia Unitaria:        {config['potencia_unitaria']:.2f} kW
Potencia Total:           {config['potencia_total']:.2f} kW ({config['potencia_total']/1000:.2f} MW)

RENDIMIENTO:
────────────
Disponibilidad:           {config['disponibilidad']:.1f}%
Factor Utilización:       {config['factor_utilizacion']:.1f}%
Factor Planta Efectivo:   {config['factor_planta_efectivo']:.1f}%

PRODUCCIÓN:
───────────
Energía Anual:            {config['energia_anual']:,.2f} MWh/año
Energía por Unidad:       {config['energia_anual']/config['num_unidades']:,.2f} MWh/año

VENTAJAS:
─────────
"""
            
            if config['num_unidades'] == 1:
                texto += """• Menor inversión inicial
• Operación más simple
• Menores costos de mantenimiento
"""
            elif config['num_unidades'] == 2:
                texto += """• Balance costo-beneficio óptimo
• Redundancia básica
• Mejor aprovechamiento de caudal variable
• Mantenimiento sin detener completamente
"""
            elif config['num_unidades'] == 3:
                texto += """• Alta confiabilidad
• Excelente aprovechamiento de caudal
• Flexibilidad operativa
• Mantenimiento escalonado
"""
            else:
                texto += """• Máxima confiabilidad
• Óptimo aprovechamiento de caudal
• Máxima flexibilidad operativa
• Redundancia completa
"""
            
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, texto)
            
            # Graficar comparación
            self.graficar_comparacion(resultado['todas'])
            
            messagebox.showinfo("Recomendación", 
                              f"Se recomienda {config['num_unidades']} unidad(es)\n\n{razon}")
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def analizar_mantenimiento(self):
        try:
            caudal = float(self.caudal_total.get())
            salto = float(self.salto_neto.get())
            ef_turb = float(self.eficiencia_turbina.get()) / 100
            ef_gen = float(self.eficiencia_generador.get()) / 100
            
            # Calcular para diferentes configuraciones
            self.fig.clear()
            ax = self.fig.add_subplot(111)
            
            resultados_mant = []
            for n in range(1, 5):
                config = self.multiples.calcular_configuracion(
                    caudal, salto, n, ef_turb, ef_gen
                )
                mant = self.multiples.analizar_mantenimiento(
                    n, config['potencia_unitaria'], dias_mantenimiento=15
                )
                resultados_mant.append({
                    'unidades': n,
                    'disponible': mant['porcentaje_disponible'],
                    'energia_perdida': mant['energia_perdida']
                })
            
            # Graficar
            unidades = [r['unidades'] for r in resultados_mant]
            disponibles = [r['disponible'] for r in resultados_mant]
            
            bars = ax.bar(unidades, disponibles, color=['#e74c3c', '#f39c12', '#2ecc71', '#27ae60'], alpha=0.7)
            ax.set_title('Potencia Disponible Durante Mantenimiento', fontweight='bold', fontsize=12)
            ax.set_xlabel('Número de Unidades')
            ax.set_ylabel('Potencia Disponible (%)')
            ax.set_ylim(0, 100)
            ax.grid(True, alpha=0.3, axis='y')
            
            # Añadir valores
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.0f}%',
                       ha='center', va='bottom', fontweight='bold')
            
            self.fig.tight_layout()
            self.canvas.draw()
            
            # Mostrar resultados
            texto = """
╔══════════════════════════════════════════════════════════════════╗
║           ANÁLISIS DE MANTENIMIENTO                              ║
╚══════════════════════════════════════════════════════════════════╝

Días de mantenimiento por unidad: 15 días/año

"""
            
            for r in resultados_mant:
                texto += f"""
{r['unidades']} UNIDAD{'ES' if r['unidades'] > 1 else ''}:
  Potencia disponible durante mantenimiento: {r['disponible']:.0f}%
  Energía perdida por mantenimiento: {r['energia_perdida']:.0f} MWh/año
  {'✅ Redundancia completa' if r['unidades'] > 1 else '❌ Sin redundancia'}

"""
            
            texto += """
CONCLUSIÓN:
Con múltiples unidades, el mantenimiento puede realizarse sin
detener completamente la central, mejorando la disponibilidad.
"""
            
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, texto)
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
from core.analisis_sensibilidad import AnalisisSensibilidad

class SensibilidadTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.analisis = AnalisisSensibilidad()
        self.setup_ui()
        
        # Registrar observador y cargar datos iniciales
        from core.datos_compartidos import DatosCompartidos
        self.datos = DatosCompartidos()
        self.datos.agregar_observador(self.on_datos_actualizados)
        self.cargar_datos_compartidos()
    
    def setup_ui(self):
        # Panel izquierdo - Parámetros
        left_frame = ttk.LabelFrame(self.frame, text="Parámetros Base", padding=10)
        left_frame.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
        
        ttk.Label(left_frame, text="PARÁMETROS TÉCNICOS", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, columnspan=2, pady=5
        )
        
        ttk.Label(left_frame, text="Caudal (m³/s):").grid(row=1, column=0, sticky='e', padx=5, pady=3)
        self.caudal = ttk.Entry(left_frame, width=15)
        self.caudal.grid(row=1, column=1, padx=5, pady=3)
        self.caudal.insert(0, "10")
        
        ttk.Label(left_frame, text="Salto Neto (m):").grid(row=2, column=0, sticky='e', padx=5, pady=3)
        self.salto = ttk.Entry(left_frame, width=15)
        self.salto.grid(row=2, column=1, padx=5, pady=3)
        self.salto.insert(0, "85")
        
        ttk.Label(left_frame, text="Eficiencia Turbina:").grid(row=3, column=0, sticky='e', padx=5, pady=3)
        self.eficiencia_turbina = ttk.Entry(left_frame, width=15)
        self.eficiencia_turbina.grid(row=3, column=1, padx=5, pady=3)
        self.eficiencia_turbina.insert(0, "0.90")
        
        ttk.Label(left_frame, text="Eficiencia Generador:").grid(row=4, column=0, sticky='e', padx=5, pady=3)
        self.eficiencia_generador = ttk.Entry(left_frame, width=15)
        self.eficiencia_generador.grid(row=4, column=1, padx=5, pady=3)
        self.eficiencia_generador.insert(0, "0.96")
        
        ttk.Label(left_frame, text="PARÁMETROS ECONÓMICOS", font=('Arial', 10, 'bold')).grid(
            row=5, column=0, columnspan=2, pady=(15,5)
        )
        
        ttk.Label(left_frame, text="Inversión (USD):").grid(row=6, column=0, sticky='e', padx=5, pady=3)
        self.inversion = ttk.Entry(left_frame, width=15)
        self.inversion.grid(row=6, column=1, padx=5, pady=3)
        self.inversion.insert(0, "5000000")
        
        ttk.Label(left_frame, text="Precio Energía (USD/kWh):").grid(row=7, column=0, sticky='e', padx=5, pady=3)
        self.precio = ttk.Entry(left_frame, width=15)
        self.precio.grid(row=7, column=1, padx=5, pady=3)
        self.precio.insert(0, "0.08")
        
        ttk.Label(left_frame, text="TIPO DE ANÁLISIS", font=('Arial', 10, 'bold')).grid(
            row=8, column=0, columnspan=2, pady=(15,5)
        )
        
        self.tipo_analisis = ttk.Combobox(left_frame, width=20, state='readonly')
        self.tipo_analisis['values'] = (
            'Sensibilidad de Caudal',
            'Sensibilidad de Salto',
            'Sensibilidad de Precio',
            'Sensibilidad de Inversión',
            'Análisis Tornado',
            'Análisis de Escenarios',
            'Simulación Monte Carlo'
        )
        self.tipo_analisis.current(0)
        self.tipo_analisis.grid(row=9, column=0, columnspan=2, padx=5, pady=5)
        
        ttk.Button(left_frame, text="Ejecutar Análisis", command=self.ejecutar_analisis).grid(
            row=10, column=0, columnspan=2, pady=15
        )
        
        # Panel derecho - Resultados
        right_frame = ttk.LabelFrame(self.frame, text="Resultados del Análisis", padding=10)
        right_frame.grid(row=0, column=1, sticky='nsew', padx=5, pady=5)
        
        # Texto de resultados
        self.result_text = tk.Text(right_frame, height=10, width=60, font=('Courier', 9))
        self.result_text.pack(fill='x', pady=(0, 10))
        
        # Gráficas
        self.fig = Figure(figsize=(10, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=right_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Configurar grid
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(0, weight=1)
    
    def ejecutar_analisis(self):
        try:
            tipo = self.tipo_analisis.get()
            
            if tipo == 'Sensibilidad de Caudal':
                self.analisis_caudal()
            elif tipo == 'Sensibilidad de Salto':
                self.analisis_salto()
            elif tipo == 'Sensibilidad de Precio':
                self.analisis_precio()
            elif tipo == 'Sensibilidad de Inversión':
                self.analisis_inversion()
            elif tipo == 'Análisis Tornado':
                self.analisis_tornado()
            elif tipo == 'Análisis de Escenarios':
                self.analisis_escenarios()
            elif tipo == 'Simulación Monte Carlo':
                self.analisis_montecarlo()
                
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error en el análisis: {str(e)}")
    
    def analisis_caudal(self):
        caudal = float(self.caudal.get())
        salto = float(self.salto.get())
        ef_turb = float(self.eficiencia_turbina.get())
        ef_gen = float(self.eficiencia_generador.get())
        
        resultados = self.analisis.analisis_caudal(caudal, salto, ef_turb, ef_gen)
        
        # Graficar
        self.fig.clear()
        ax = self.fig.add_subplot(111)
        
        porcentajes = [r['porcentaje'] for r in resultados]
        potencias = [r['resultado'] for r in resultados]
        
        ax.plot(porcentajes, potencias, 'b-', linewidth=2)
        ax.axvline(x=0, color='r', linestyle='--', label='Valor base')
        ax.axhline(y=potencias[len(potencias)//2], color='r', linestyle='--', alpha=0.5)
        ax.fill_between(porcentajes, potencias, alpha=0.3)
        
        ax.set_title('Sensibilidad del Caudal', fontweight='bold', fontsize=12)
        ax.set_xlabel('Variación del Caudal (%)')
        ax.set_ylabel('Potencia Eléctrica (kW)')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        self.fig.tight_layout()
        self.canvas.draw()
        
        # Mostrar resultados
        pot_base = potencias[len(potencias)//2]
        pot_min = min(potencias)
        pot_max = max(potencias)
        
        texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║           ANÁLISIS DE SENSIBILIDAD - CAUDAL                      ║
╚══════════════════════════════════════════════════════════════════╝

Potencia Base:            {pot_base:.2f} kW
Potencia Mínima (-30%):   {pot_min:.2f} kW
Potencia Máxima (+30%):   {pot_max:.2f} kW

Variación Total:          {pot_max - pot_min:.2f} kW
Sensibilidad:             {(pot_max - pot_min)/pot_base*100:.1f}%

CONCLUSIÓN:
Una variación de ±30% en el caudal produce una variación de
±{(pot_max - pot_base)/pot_base*100:.1f}% en la potencia eléctrica.
        """
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, texto)
    
    def analisis_salto(self):
        caudal = float(self.caudal.get())
        salto = float(self.salto.get())
        ef_turb = float(self.eficiencia_turbina.get())
        ef_gen = float(self.eficiencia_generador.get())
        
        resultados = self.analisis.analisis_salto(salto, caudal, ef_turb, ef_gen)
        
        # Graficar
        self.fig.clear()
        ax = self.fig.add_subplot(111)
        
        porcentajes = [r['porcentaje'] for r in resultados]
        potencias = [r['resultado'] for r in resultados]
        
        ax.plot(porcentajes, potencias, 'g-', linewidth=2)
        ax.axvline(x=0, color='r', linestyle='--', label='Valor base')
        ax.fill_between(porcentajes, potencias, alpha=0.3, color='green')
        
        ax.set_title('Sensibilidad del Salto Neto', fontweight='bold', fontsize=12)
        ax.set_xlabel('Variación del Salto (%)')
        ax.set_ylabel('Potencia Eléctrica (kW)')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        self.fig.tight_layout()
        self.canvas.draw()
        self._guardar_grafica_para_reporte("Sensibilidad Salto")
        
        # Mostrar resultados
        pot_base = potencias[len(potencias)//2]
        pot_min = min(potencias)
        pot_max = max(potencias)
        
        texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║           ANÁLISIS DE SENSIBILIDAD - SALTO NETO                  ║
╚══════════════════════════════════════════════════════════════════╝

Potencia Base:            {pot_base:.2f} kW
Potencia Mínima (-20%):   {pot_min:.2f} kW
Potencia Máxima (+20%):   {pot_max:.2f} kW

Variación Total:          {pot_max - pot_min:.2f} kW
Sensibilidad:             {(pot_max - pot_min)/pot_base*100:.1f}%

CONCLUSIÓN:
Una variación de ±20% en el salto neto produce una variación de
±{(pot_max - pot_base)/pot_base*100:.1f}% en la potencia eléctrica.
        """
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, texto)
    
    def analisis_tornado(self):
        parametros = {
            'caudal': float(self.caudal.get()),
            'salto': float(self.salto.get()),
            'eficiencia': float(self.eficiencia_turbina.get()),
            'precio': float(self.precio.get()),
            'inversion': float(self.inversion.get())
        }
        
        resultados = self.analisis.analisis_tornado(parametros)
        
        # Graficar
        self.fig.clear()
        ax = self.fig.add_subplot(111)
        
        parametros_nombres = [r['parametro'] for r in resultados]
        impactos_pos = [r['impacto_positivo'] for r in resultados]
        impactos_neg = [r['impacto_negativo'] for r in resultados]
        
        y_pos = np.arange(len(parametros_nombres))
        
        ax.barh(y_pos, impactos_pos, align='center', color='green', alpha=0.7, label='Impacto Positivo')
        ax.barh(y_pos, impactos_neg, align='center', color='red', alpha=0.7, label='Impacto Negativo')
        
        ax.set_yticks(y_pos)
        ax.set_yticklabels(parametros_nombres)
        ax.set_xlabel('Impacto en VAN (%)')
        ax.set_title('Diagrama de Tornado - Análisis de Sensibilidad', fontweight='bold', fontsize=12)
        ax.axvline(x=0, color='black', linewidth=0.8)
        ax.legend()
        ax.grid(True, alpha=0.3, axis='x')
        
        self.fig.tight_layout()
        self.canvas.draw()
        self._guardar_grafica_para_reporte("Diagrama Tornado")
        
        # Mostrar resultados
        texto = """
╔══════════════════════════════════════════════════════════════════╗
║           ANÁLISIS TORNADO - SENSIBILIDAD DEL VAN                ║
╚══════════════════════════════════════════════════════════════════╝

Parámetros ordenados por impacto (mayor a menor):

"""
        for i, r in enumerate(resultados, 1):
            texto += f"{i}. {r['parametro']:20} Impacto: ±{r['impacto_total']/2:.1f}%\n"
        
        texto += """
CONCLUSIÓN:
Los parámetros en la parte superior tienen mayor impacto en el VAN.
Se recomienda mayor atención en su estimación y control.
        """
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, texto)
    
    def analisis_escenarios(self):
        parametros = {
            'caudal': float(self.caudal.get()),
            'salto': float(self.salto.get()),
            'eficiencia': float(self.eficiencia_turbina.get()),
            'precio': float(self.precio.get()),
            'inversion': float(self.inversion.get())
        }
        
        escenarios = self.analisis.analisis_escenarios(parametros)
        
        # Graficar
        self.fig.clear()
        ax = self.fig.add_subplot(111)
        
        nombres = ['Pesimista', 'Base', 'Optimista']
        vans = [
            escenarios['pesimista']['resultado'],
            escenarios['base']['resultado'],
            escenarios['optimista']['resultado']
        ]
        colors = ['#e74c3c', '#f39c12', '#2ecc71']
        
        bars = ax.bar(nombres, vans, color=colors, alpha=0.7)
        ax.axhline(y=0, color='black', linestyle='--', linewidth=0.8)
        ax.set_ylabel('VAN (USD)')
        ax.set_title('Análisis de Escenarios', fontweight='bold', fontsize=12)
        ax.grid(True, alpha=0.3, axis='y')
        
        # Añadir valores en las barras
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'${height:,.0f}',
                   ha='center', va='bottom' if height > 0 else 'top',
                   fontweight='bold')
        
        self.fig.tight_layout()
        self.canvas.draw()
        self._guardar_grafica_para_reporte("Escenarios")
        
        # Mostrar resultados
        texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║           ANÁLISIS DE ESCENARIOS                                 ║
╚══════════════════════════════════════════════════════════════════╝

ESCENARIO PESIMISTA:
  Caudal:     {escenarios['pesimista']['parametros']['caudal']:.2f} m³/s (-15%)
  Precio:     ${escenarios['pesimista']['parametros']['precio']:.4f}/kWh (-20%)
  Inversión:  ${escenarios['pesimista']['parametros']['inversion']:,.0f} (+15%)
  VAN:        ${escenarios['pesimista']['resultado']:,.2f}

ESCENARIO BASE:
  Caudal:     {escenarios['base']['parametros']['caudal']:.2f} m³/s
  Precio:     ${escenarios['base']['parametros']['precio']:.4f}/kWh
  Inversión:  ${escenarios['base']['parametros']['inversion']:,.0f}
  VAN:        ${escenarios['base']['resultado']:,.2f}

ESCENARIO OPTIMISTA:
  Caudal:     {escenarios['optimista']['parametros']['caudal']:.2f} m³/s (+15%)
  Precio:     ${escenarios['optimista']['parametros']['precio']:.4f}/kWh (+20%)
  Inversión:  ${escenarios['optimista']['parametros']['inversion']:,.0f} (-10%)
  VAN:        ${escenarios['optimista']['resultado']:,.2f}

CONCLUSIÓN:
{'✓ Proyecto viable en todos los escenarios' if min(vans) > 0 else '⚠ Proyecto con riesgo en escenario pesimista'}
        """
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, texto)
    
    def analisis_montecarlo(self):
        parametros = {
            'caudal': float(self.caudal.get()),
            'salto': float(self.salto.get()),
            'eficiencia': float(self.eficiencia_turbina.get()),
            'precio': float(self.precio.get()),
            'inversion': float(self.inversion.get())
        }
        
        # Ejecutar simulación
        messagebox.showinfo("Simulación", "Ejecutando 1000 simulaciones Monte Carlo...\nEsto puede tomar unos segundos.")
        resultados = self.analisis.analisis_montecarlo(parametros, num_simulaciones=1000)
        
        # Graficar
        self.fig.clear()
        ax = self.fig.add_subplot(111)
        
        ax.hist(resultados['resultados'], bins=50, color='#3498db', alpha=0.7, edgecolor='black')
        ax.axvline(x=resultados['media'], color='red', linestyle='--', linewidth=2, label=f"Media: ${resultados['media']:,.0f}")
        ax.axvline(x=0, color='black', linestyle='-', linewidth=1)
        
        ax.set_xlabel('VAN (USD)')
        ax.set_ylabel('Frecuencia')
        ax.set_title('Simulación Monte Carlo - Distribución del VAN', fontweight='bold', fontsize=12)
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')
        
        self.fig.tight_layout()
        self.canvas.draw()
        self._guardar_grafica_para_reporte("Monte Carlo")
        
        # Mostrar resultados
        texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║           SIMULACIÓN MONTE CARLO (1000 iteraciones)              ║
╚══════════════════════════════════════════════════════════════════╝

ESTADÍSTICAS DEL VAN:
  Media:                ${resultados['media']:,.2f}
  Mediana:              ${resultados['mediana']:,.2f}
  Desviación Estándar:  ${resultados['std']:,.2f}
  Mínimo:               ${resultados['min']:,.2f}
  Máximo:               ${resultados['max']:,.2f}

PERCENTILES:
  10%:                  ${resultados['percentil_10']:,.2f}
  90%:                  ${resultados['percentil_90']:,.2f}

PROBABILIDAD:
  VAN > 0:              {resultados['prob_van_positivo']:.1f}%

CONCLUSIÓN:
{'✓ Proyecto con alta probabilidad de éxito' if resultados['prob_van_positivo'] > 70 else '⚠ Proyecto con riesgo significativo'}
Rango de confianza 80%: ${resultados['percentil_10']:,.0f} a ${resultados['percentil_90']:,.0f}
        """
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, texto)
    
    def analisis_precio(self):
        # inputs
        try:
            precio_base = float(self.precio.get())
            inversion = float(self.inversion.get())
            caudal = float(self.caudal.get())
            salto = float(self.salto.get())
            ef_turb = float(self.eficiencia_turbina.get())
            ef_gen = float(self.eficiencia_generador.get())
        except ValueError:
             messagebox.showerror("Error", "Verifique los valores numéricos de entrada")
             return

        # Pre-cálculos para estimar energía y costos OM
        potencia = 9.81 * caudal * salto * ef_turb * ef_gen  # kW
        energia_anual = potencia * 8760 * 0.7 / 1000  # MWh/año (Factor planta 0.7 estandar)
        costos_om = inversion * 0.02 # Estimado 2%

        resultados = self.analisis.analisis_precio_energia(precio_base, energia_anual, costos_om)
        
        # Graficar
        self.fig.clear()
        ax = self.fig.add_subplot(111)
        
        porcentajes = [r['porcentaje'] for r in resultados]
        ingresos = [r['resultado'] for r in resultados]
        
        ax.plot(porcentajes, ingresos, 'm-', linewidth=2) # Magenta
        ax.axvline(x=0, color='r', linestyle='--', label='Valor base')
        ax.axhline(y=ingresos[len(ingresos)//2], color='r', linestyle='--', alpha=0.5)
        ax.fill_between(porcentajes, ingresos, alpha=0.3, color='magenta')
        
        ax.set_title('Sensibilidad del Precio de Energía', fontweight='bold', fontsize=12)
        ax.set_xlabel('Variación del Precio (%)')
        ax.set_ylabel('Flujo Neto Anual (USD/año)')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        # Formato moneda eje Y
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:,.0f}k'))

        self.fig.tight_layout()
        self.canvas.draw()
        
        # Mostrar resultados
        val_base = ingresos[len(ingresos)//2]
        val_min = min(ingresos)
        val_max = max(ingresos)
        
        texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║        ANÁLISIS DE SENSIBILIDAD - PRECIO DE ENERGÍA              ║
╚══════════════════════════════════════════════════════════════════╝

Precio Base:              ${precio_base:.4f} /kWh
Flujo Neto Base:          ${val_base:,.2f} /año

Escenario Pesimista (-40%): ${val_min:,.2f} /año
Escenario Optimista (+40%): ${val_max:,.2f} /año

Sensibilidad:
Por cada 10% de cambio en el precio, el flujo neto varía en:
${(val_max - val_min)/8:,.2f} /año aprox.

CONCLUSIÓN:
El precio de energía afecta directamente los ingresos.
Se requiere un precio mínimo de ${(costos_om/(energia_anual*1000)):.4f}/kWh para cubrir costos O&M.
        """
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, texto)

    def analisis_inversion(self):
        # inputs
        try:
            inversion_base = float(self.inversion.get())
            precio = float(self.precio.get())
            caudal = float(self.caudal.get())
            salto = float(self.salto.get())
            ef_turb = float(self.eficiencia_turbina.get())
            ef_gen = float(self.eficiencia_generador.get())
        except ValueError:
             messagebox.showerror("Error", "Verifique los valores numéricos de entrada")
             return

        # Pre-cálculos
        potencia = 9.81 * caudal * salto * ef_turb * ef_gen  # kW
        energia_anual_mwh = potencia * 8760 * 0.7 / 1000 
        
        ingreso_bruto = energia_anual_mwh * precio * 1000
        costos_om = inversion_base * 0.02 # Usamos el base para estimar flujo promedio
        flujo_neto_anual = ingreso_bruto - costos_om

        # Llamar al core
        resultados = self.analisis.analisis_inversion(
            inversion_base, flujo_neto_anual, vida_util=25, tasa_descuento=0.10
        )
        
        # Graficar
        self.fig.clear()
        ax = self.fig.add_subplot(111)
        
        porcentajes = [r['porcentaje'] for r in resultados]
        vans = [r['resultado'] for r in resultados]
        
        ax.plot(porcentajes, vans, 'c-', linewidth=2) # Cyan
        ax.axvline(x=0, color='r', linestyle='--', label='Inversión base')
        ax.axhline(y=0, color='k', linestyle='-', linewidth=1) # Eje 0
        ax.fill_between(porcentajes, vans, alpha=0.3, color='cyan')
        
        ax.set_title('Sensibilidad de la Inversión (CAPEX)', fontweight='bold', fontsize=12)
        ax.set_xlabel('Variación de la Inversión (%)')
        ax.set_ylabel('VAN del Proyecto (USD)')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        # Formato moneda
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:,.1f}M'))

        self.fig.tight_layout()
        self.canvas.draw()
        
        # Mostrar resultados
        van_base = vans[len(vans)//2]
        van_min = vans[-1] # Mayor inversión -> menor VAN (ojo con el orden de variaciones)
        van_max = vans[0]  # Menor inversión -> mayor VAN
        
        # Encontrar punto de equilibrio (VAN=0) si existe en el rango
        inversion_limite = "N/A"
        # Estimación lineal rápida: VAN = A - Inversion
        # VAN_base = Flujos_descontados - Inversion_base
        # 0 = Flujos_descontados - Inversion_max
        # Inversion_max = Flujos_descontados = VAN_base + Inversion_base
        inv_max_calc = van_base + inversion_base
        
        texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║        ANÁLISIS DE SENSIBILIDAD - INVERSIÓN (CAPEX)              ║
╚══════════════════════════════════════════════════════════════════╝

Inversión Base:           ${inversion_base:,.0f}
VAN Base:                 ${van_base:,.0f}

Impacto:
Si la inversión sube un 30%:  VAN = ${vans[-1]:,.2f}
Si la inversión baja un 30%:  VAN = ${vans[0]:,.2f}

ANÁLISIS DE RIEGO:
Inversión Máxima Soportable (VAN=0):
${inv_max_calc:,.2f}

Esto representa un sobrecosto máximo permitido del:
{((inv_max_calc - inversion_base)/inversion_base)*100:.1f}%

CONCLUSIÓN:
{'✓ Proyecto robusto ante sobrecostos' if inv_max_calc > inversion_base * 1.2 else '⚠ Cuidado: El proyecto es muy sensible al CAPEX'}
        """
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, texto)

    def cargar_datos_compartidos(self):
        """Carga los parámetros base desde los cálculos del proyecto"""
        try:
            # Obtener datos
            caudal = self.datos.get('hidraulica', 'caudal')
            salto_neto = self.datos.get('hidraulica', 'salto_neto')
            ef_turb = self.datos.get('hidraulica', 'eficiencia_turbina')
            ef_gen = self.datos.get('hidraulica', 'eficiencia_generador')
            
            inversion = self.datos.get('economico', 'inversion_total')
            precio = self.datos.get('economico', 'precio_energia')
            
            # Actualizar campos si hay datos válidos (>0)
            if caudal and caudal > 0:
                self.caudal.delete(0, tk.END)
                self.caudal.insert(0, str(caudal))
                
            if salto_neto and salto_neto > 0:
                self.salto.delete(0, tk.END)
                self.salto.insert(0, "{:.2f}".format(salto_neto))
                
            if ef_turb and ef_turb > 0:
                self.eficiencia_turbina.delete(0, tk.END)
                self.eficiencia_turbina.insert(0, str(ef_turb))
                
            if ef_gen and ef_gen > 0:
                self.eficiencia_generador.delete(0, tk.END)
                self.eficiencia_generador.insert(0, str(ef_gen))
                
            if inversion and inversion > 0:
                self.inversion.delete(0, tk.END)
                self.inversion.insert(0, str(inversion))
                
            if precio and precio > 0:
                self.precio.delete(0, tk.END)
                self.precio.insert(0, str(precio))
                
        except Exception:
            pass # Fallently fail if data structure is not ready

    def on_datos_actualizados(self, seccion, clave, valor):
        """Callback para actualización automática"""
        # Solo actualizamos si entramos en la pestaña o si el usuario lo solicita explícitamente
        # Para evitar sobrescribir lo que el usuario esté editando en ese momento.
        pass

    def _guardar_grafica_para_reporte(self, tipo_analisis):
        """Guarda la figura actual en un archivo temporal para el reporte"""
        import tempfile
        import os
        try:
            fd, temp_path = tempfile.mkstemp(suffix='.png')
            os.close(fd)
            self.fig.savefig(temp_path, dpi=100)
            
            # Guardamos en una sección especial 'reporte_extras'
            extras = self.datos.get('reporte_extras') or {}
            extras['sensibilidad_img'] = temp_path
            extras['sensibilidad_tipo'] = tipo_analisis
            self.datos.set_seccion('reporte_extras', extras)
            print(f"Gráfica de sensibilidad guardada para reporte: {tipo_analisis}")
        except Exception as e:
            print(f"Error guardando imagen sensibilidad: {e}")

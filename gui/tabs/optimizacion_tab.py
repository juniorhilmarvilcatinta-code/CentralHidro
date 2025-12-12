import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
from core.optimizador import Optimizador
from core.datos_compartidos import DatosCompartidos

class OptimizacionTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.optimizador = Optimizador()
        self.datos = DatosCompartidos()
        self.setup_ui()
    
    def setup_ui(self):
        # Panel izquierdo - Parámetros
        left_frame = ttk.LabelFrame(self.frame, text="Parámetros de Optimización", padding=10)
        left_frame.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
        
        ttk.Label(left_frame, text="DATOS DEL PROYECTO", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, columnspan=2, pady=5
        )
        
        ttk.Label(left_frame, text="Caudal Total (m³/s):").grid(row=1, column=0, sticky='e', padx=5, pady=3)
        self.caudal = ttk.Entry(left_frame, width=15)
        self.caudal.grid(row=1, column=1, padx=5, pady=3)
        
        ttk.Label(left_frame, text="Salto Bruto (m):").grid(row=2, column=0, sticky='e', padx=5, pady=3)
        self.salto_bruto = ttk.Entry(left_frame, width=15)
        self.salto_bruto.grid(row=2, column=1, padx=5, pady=3)
        
        ttk.Label(left_frame, text="Longitud Tubería (m):").grid(row=3, column=0, sticky='e', padx=5, pady=3)
        self.longitud = ttk.Entry(left_frame, width=15)
        self.longitud.grid(row=3, column=1, padx=5, pady=3)
        
        ttk.Label(left_frame, text="Precio Energía (USD/kWh):").grid(row=4, column=0, sticky='e', padx=5, pady=3)
        self.precio_energia = ttk.Entry(left_frame, width=15)
        self.precio_energia.grid(row=4, column=1, padx=5, pady=3)
        self.precio_energia.insert(0, "0.08")
        
        ttk.Button(left_frame, text="Cargar Datos del Proyecto", 
                  command=self.cargar_datos).grid(row=5, column=0, columnspan=2, pady=10)
        
        ttk.Separator(left_frame, orient='horizontal').grid(row=6, column=0, columnspan=2, sticky='ew', pady=10)
        
        ttk.Label(left_frame, text="TIPO DE OPTIMIZACIÓN", font=('Arial', 10, 'bold')).grid(
            row=7, column=0, columnspan=2, pady=5
        )
        
        ttk.Button(left_frame, text="🔧 Optimizar Diámetro", 
                  command=self.optimizar_diametro, width=25).grid(row=8, column=0, columnspan=2, pady=5)
        
        ttk.Button(left_frame, text="⚙️ Optimizar Configuración Completa", 
                  command=self.optimizar_completo, width=25).grid(row=9, column=0, columnspan=2, pady=5)
        
        ttk.Button(left_frame, text="💰 Calcular Precio Mínimo", 
                  command=self.calcular_precio_minimo, width=25).grid(row=10, column=0, columnspan=2, pady=5)
        
        ttk.Button(left_frame, text="💡 Obtener Recomendaciones", 
                  command=self.obtener_recomendaciones, width=25).grid(row=11, column=0, columnspan=2, pady=5)
        
        # Panel derecho - Resultados
        right_frame = ttk.LabelFrame(self.frame, text="Resultados de Optimización", padding=10)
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
        salto_bruto = self.datos.get('hidraulica', 'salto_bruto')
        longitud = self.datos.get('hidraulica', 'longitud_tuberia')
        
        if caudal > 0:
            self.caudal.delete(0, tk.END)
            self.caudal.insert(0, str(caudal))
        
        if salto_bruto > 0:
            self.salto_bruto.delete(0, tk.END)
            self.salto_bruto.insert(0, str(salto_bruto))
        
        if longitud > 0:
            self.longitud.delete(0, tk.END)
            self.longitud.insert(0, str(longitud))
        
        if caudal > 0 and salto_bruto > 0:
            messagebox.showinfo("Éxito", "Datos cargados desde el proyecto")
    
    def optimizar_diametro(self):
        try:
            caudal = float(self.caudal.get())
            salto_bruto = float(self.salto_bruto.get())
            longitud = float(self.longitud.get())
            
            # Mostrar mensaje de espera
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, "Optimizando... Por favor espere...")
            self.result_text.update()
            
            # Optimizar
            resultado = self.optimizador.optimizar_diametro_tuberia(
                caudal, longitud, salto_bruto
            )
            
            if resultado['exito']:
                # Mostrar resultados
                texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║           OPTIMIZACIÓN DE DIÁMETRO DE TUBERÍA                    ║
╚══════════════════════════════════════════════════════════════════╝

✅ OPTIMIZACIÓN EXITOSA

DIÁMETRO ÓPTIMO:          {resultado['diametro_optimo']:.3f} m

RESULTADOS:
───────────
Salto Neto:               {resultado['salto_neto']:.2f} m
Pérdidas Totales:         {resultado['perdidas_totales']:.2f} m
Velocidad en Tubería:     {resultado['velocidad']:.2f} m/s
Potencia Eléctrica:       {resultado['potencia']:.2f} kW

ANÁLISIS ECONÓMICO:
──────────────────
VAN Optimizado:           ${resultado['van_optimo']:,.2f} USD

RECOMENDACIÓN:
─────────────
Usar tubería de diámetro {resultado['diametro_optimo']:.3f} m
{'✓ Velocidad adecuada (3-5 m/s)' if 3 <= resultado['velocidad'] <= 5 else '⚠️ Verificar velocidad'}
                """
                
                self.result_text.delete(1.0, tk.END)
                self.result_text.insert(1.0, texto)
                
                # Graficar
                self.graficar_optimizacion_diametro(caudal, longitud, salto_bruto, resultado)
                
                # Guardar en datos compartidos
                self.datos.set('hidraulica', 'diametro_tuberia', resultado['diametro_optimo'])
                
            else:
                messagebox.showerror("Error", "No se pudo optimizar. Verificar parámetros.")
                
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def graficar_optimizacion_diametro(self, caudal, longitud, salto_bruto, resultado_optimo):
        """Grafica curva de optimización"""
        self.fig.clear()
        
        # Generar curva
        diametros = np.linspace(0.3, 3.0, 50)
        vans = []
        velocidades = []
        potencias = []
        
        for d in diametros:
            try:
                perdidas = self.optimizador.calc_hidraulica.calcular_perdidas_tuberia(
                    longitud, d, caudal, 0.0015
                )
                velocidad = self.optimizador.calc_hidraulica.calcular_velocidad_tuberia(caudal, d)
                perdidas_sing = self.optimizador.calc_hidraulica.calcular_perdidas_singulares(velocidad, 2.5)
                salto_neto = salto_bruto - perdidas - perdidas_sing
                
                if salto_neto > 0:
                    potencia = self.optimizador.calc_hidraulica.calcular_potencia_hidraulica(caudal, salto_neto) * 0.85
                    
                    # VAN simplificado
                    energia_anual = potencia * 8760 * 0.70 / 1000
                    ingreso_anual = energia_anual * 0.08 * 1000
                    volumen = np.pi * (d/2)**2 * longitud
                    costo = volumen * 5000
                    costo_om = costo * 0.02
                    
                    van = -costo
                    for año in range(1, 26):
                        van += (ingreso_anual - costo_om) / ((1 + 0.10) ** año)
                    
                    vans.append(van)
                    velocidades.append(velocidad)
                    potencias.append(potencia)
                else:
                    vans.append(-1e6)
                    velocidades.append(0)
                    potencias.append(0)
            except:
                vans.append(-1e6)
                velocidades.append(0)
                potencias.append(0)
        
        # Crear subplots
        ax1 = self.fig.add_subplot(2, 2, 1)
        ax2 = self.fig.add_subplot(2, 2, 2)
        ax3 = self.fig.add_subplot(2, 2, 3)
        ax4 = self.fig.add_subplot(2, 2, 4)
        
        # Gráfica 1: VAN vs Diámetro
        ax1.plot(diametros, np.array(vans)/1e6, 'b-', linewidth=2)
        ax1.axvline(x=resultado_optimo['diametro_optimo'], color='r', linestyle='--', 
                   label=f"Óptimo: {resultado_optimo['diametro_optimo']:.3f} m")
        ax1.set_title('VAN vs Diámetro', fontweight='bold')
        ax1.set_xlabel('Diámetro (m)')
        ax1.set_ylabel('VAN (M USD)')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        
        # Gráfica 2: Velocidad vs Diámetro
        ax2.plot(diametros, velocidades, 'g-', linewidth=2)
        ax2.axhline(y=3, color='orange', linestyle='--', alpha=0.5, label='Rango óptimo')
        ax2.axhline(y=5, color='orange', linestyle='--', alpha=0.5)
        ax2.axvline(x=resultado_optimo['diametro_optimo'], color='r', linestyle='--')
        ax2.set_title('Velocidad vs Diámetro', fontweight='bold')
        ax2.set_xlabel('Diámetro (m)')
        ax2.set_ylabel('Velocidad (m/s)')
        ax2.grid(True, alpha=0.3)
        ax2.legend()
        
        # Gráfica 3: Potencia vs Diámetro
        ax3.plot(diametros, np.array(potencias)/1000, 'm-', linewidth=2)
        ax3.axvline(x=resultado_optimo['diametro_optimo'], color='r', linestyle='--')
        ax3.set_title('Potencia vs Diámetro', fontweight='bold')
        ax3.set_xlabel('Diámetro (m)')
        ax3.set_ylabel('Potencia (MW)')
        ax3.grid(True, alpha=0.3)
        
        # Gráfica 4: Resumen
        ax4.axis('off')
        resumen = f"""
PUNTO ÓPTIMO

Diámetro: {resultado_optimo['diametro_optimo']:.3f} m
VAN: ${resultado_optimo['van_optimo']/1e6:.2f} M
Potencia: {resultado_optimo['potencia']:.0f} kW
Velocidad: {resultado_optimo['velocidad']:.2f} m/s

{'✓ Configuración óptima' if resultado_optimo['exito'] else '⚠️ Revisar'}
        """
        ax4.text(0.1, 0.5, resumen, fontsize=11, family='monospace',
                verticalalignment='center')
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def optimizar_completo(self):
        try:
            caudal = float(self.caudal.get())
            salto_bruto = float(self.salto_bruto.get())
            longitud = float(self.longitud.get())
            precio = float(self.precio_energia.get())
            
            # Mostrar mensaje
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, "Optimizando configuración completa...\nEsto puede tomar unos segundos...")
            self.result_text.update()
            
            # Optimizar
            resultado = self.optimizador.optimizar_configuracion_completa(
                caudal, salto_bruto, longitud, precio
            )
            
            if resultado['exito']:
                config = resultado['configuracion_optima']
                
                texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║           OPTIMIZACIÓN DE CONFIGURACIÓN COMPLETA                 ║
╚══════════════════════════════════════════════════════════════════╝

✅ CONFIGURACIÓN ÓPTIMA ENCONTRADA

CONFIGURACIÓN:
─────────────
Número de Unidades:       {config['num_unidades']}
Diámetro Tubería:         {config['diametro']:.3f} m
Salto Neto:               {config['salto_neto']:.2f} m
Velocidad:                {config['velocidad']:.2f} m/s

POTENCIA Y ENERGÍA:
──────────────────
Potencia Total:           {config['potencia_total']:.2f} kW ({config['potencia_total']/1000:.2f} MW)
Energía Anual:            {config['energia_anual']:,.2f} MWh/año

ANÁLISIS ECONÓMICO:
──────────────────
Costo Total:              ${config['costo_total']:,.2f} USD
VAN:                      ${config['van']:,.2f} USD
Costo por kW:             ${config['costo_total']/config['potencia_total']:.2f} USD/kW

RECOMENDACIÓN:
─────────────
✓ Instalar {config['num_unidades']} unidad(es) de {config['potencia_total']/config['num_unidades']:.0f} kW
✓ Tubería de {config['diametro']:.3f} m de diámetro
✓ VAN positivo - Proyecto viable
                """
                
                self.result_text.delete(1.0, tk.END)
                self.result_text.insert(1.0, texto)
                
                # Graficar comparación
                self.graficar_comparacion_configs(resultado['todas_configuraciones'])
                
            else:
                messagebox.showerror("Error", resultado.get('mensaje', 'No se pudo optimizar'))
                
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def graficar_comparacion_configs(self, configs):
        """Grafica comparación de configuraciones"""
        self.fig.clear()
        
        ax1 = self.fig.add_subplot(2, 2, 1)
        ax2 = self.fig.add_subplot(2, 2, 2)
        ax3 = self.fig.add_subplot(2, 2, 3)
        ax4 = self.fig.add_subplot(2, 2, 4)
        
        unidades = [c['num_unidades'] for c in configs]
        vans = [c['van']/1e6 for c in configs]
        costos = [c['costo_total']/1e6 for c in configs]
        energias = [c['energia_anual']/1000 for c in configs]
        potencias = [c['potencia_total']/1000 for c in configs]
        
        # VAN
        bars1 = ax1.bar(unidades, vans, color='#2ecc71', alpha=0.7)
        ax1.set_title('VAN por Configuración', fontweight='bold')
        ax1.set_xlabel('Número de Unidades')
        ax1.set_ylabel('VAN (M USD)')
        ax1.grid(True, alpha=0.3, axis='y')
        
        # Marcar óptimo
        idx_max = vans.index(max(vans))
        bars1[idx_max].set_color('#e74c3c')
        
        # Costo
        ax2.bar(unidades, costos, color='#3498db', alpha=0.7)
        ax2.set_title('Costo Total', fontweight='bold')
        ax2.set_xlabel('Número de Unidades')
        ax2.set_ylabel('Costo (M USD)')
        ax2.grid(True, alpha=0.3, axis='y')
        
        # Energía
        ax3.bar(unidades, energias, color='#f39c12', alpha=0.7)
        ax3.set_title('Energía Anual', fontweight='bold')
        ax3.set_xlabel('Número de Unidades')
        ax3.set_ylabel('Energía (GWh/año)')
        ax3.grid(True, alpha=0.3, axis='y')
        
        # Potencia
        ax4.bar(unidades, potencias, color='#9b59b6', alpha=0.7)
        ax4.set_title('Potencia Total', fontweight='bold')
        ax4.set_xlabel('Número de Unidades')
        ax4.set_ylabel('Potencia (MW)')
        ax4.grid(True, alpha=0.3, axis='y')
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def calcular_precio_minimo(self):
        try:
            # Usar datos del proyecto
            potencia = self.datos.get('hidraulica', 'potencia_electrica')
            
            if potencia <= 0:
                messagebox.showwarning("Advertencia", 
                    "Primero calcule la potencia en la pestaña de Hidráulica")
                return
            
            # Estimar energía
            energia_anual = potencia * 8760 * 0.70 / 1000  # MWh
            
            # Estimar inversión
            inversion = potencia * 2500  # USD/kW típico
            
            # Calcular precio mínimo
            resultado = self.optimizador.optimizar_precio_venta(
                potencia, energia_anual, inversion, tir_objetivo=12
            )
            
            if resultado['exito']:
                texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║           PRECIO MÍNIMO DE VENTA DE ENERGÍA                      ║
╚══════════════════════════════════════════════════════════════════╝

PARÁMETROS:
──────────
Potencia Instalada:       {potencia:.2f} kW
Energía Anual:            {energia_anual:,.2f} MWh/año
Inversión Estimada:       ${inversion:,.2f} USD
TIR Objetivo:             {resultado['tir_objetivo']}%

RESULTADO:
─────────
PRECIO MÍNIMO:            ${resultado['precio_minimo']:.4f} USD/kWh

Ingreso Anual Mínimo:     ${resultado['ingreso_anual_minimo']:,.2f} USD/año

ANÁLISIS:
────────
{'✓ Precio competitivo' if resultado['precio_minimo'] < 0.10 else '⚠️ Precio alto'}
{'✓ Proyecto viable con precio de mercado' if resultado['precio_minimo'] < 0.08 else '⚠️ Requiere precio premium'}

RECOMENDACIÓN:
─────────────
Negociar precio de venta ≥ ${resultado['precio_minimo']:.4f} USD/kWh
para alcanzar TIR del {resultado['tir_objetivo']}%
                """
                
                self.result_text.delete(1.0, tk.END)
                self.result_text.insert(1.0, texto)
                
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def obtener_recomendaciones(self):
        """Obtiene recomendaciones de mejora"""
        config_actual = {
            'caudal': float(self.caudal.get()) if self.caudal.get() else 0,
            'salto_bruto': float(self.salto_bruto.get()) if self.salto_bruto.get() else 0,
            'velocidad': self.datos.get('hidraulica', 'velocidad_tuberia'),
            'perdidas_totales': self.datos.get('hidraulica', 'perdidas_totales'),
            'potencia_total': self.datos.get('hidraulica', 'potencia_electrica'),
            'num_unidades': self.datos.get('turbina', 'numero_unidades'),
            'van': self.datos.get('economico', 'van')
        }
        
        recomendaciones = self.optimizador.recomendar_mejoras(config_actual)
        
        if recomendaciones:
            texto = """
╔══════════════════════════════════════════════════════════════════╗
║           RECOMENDACIONES DE MEJORA                              ║
╚══════════════════════════════════════════════════════════════════╝

"""
            for i, rec in enumerate(recomendaciones, 1):
                prioridad_emoji = {
                    'Crítica': '🔴',
                    'Alta': '🟠',
                    'Media': '🟡',
                    'Baja': '🟢'
                }.get(rec['prioridad'], '⚪')
                
                texto += f"""
{i}. {prioridad_emoji} {rec['tipo'].upper()} - Prioridad {rec['prioridad']}
   ─────────────────────────────────────────────────────────
   {rec['mensaje']}
   
   Impacto: {rec['impacto']}

"""
            
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, texto)
        else:
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, "\n\n✅ No hay recomendaciones.\nLa configuración actual es óptima.")

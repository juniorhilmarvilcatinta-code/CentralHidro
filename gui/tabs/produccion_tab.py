import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
from core.produccion_mensual import ProduccionMensual
from core.datos_compartidos import DatosCompartidos

class ProduccionTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.produccion = ProduccionMensual()
        self.datos = DatosCompartidos()
        self.resultado_base = None
        self.setup_ui()
        
        # Registrar observador para actualizaciones automáticas
        self.datos.agregar_observador(self.actualizar_desde_observador)
        
        # Cargar datos iniciales si existen
        self.cargar_datos()
    
    def actualizar_desde_observador(self, seccion, clave, valor):
        """Callback para cuando cambian los datos compartidos"""
        if seccion in ['hidraulica', 'turbina', 'caudales']:
            # Programar la actualización en el hilo principal de la UI
            self.frame.after(100, self.cargar_datos)

    def setup_ui(self):
        # Panel izquierdo
        left_frame = ttk.LabelFrame(self.frame, text="Parámetros", padding=10)
        left_frame.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
        
        # ... (resto del setup_ui igual) ...
        
        ttk.Label(left_frame, text="DATOS", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, columnspan=2, pady=5
        )
        
        ttk.Label(left_frame, text="Salto Neto (m):").grid(row=1, column=0, sticky='e', padx=5, pady=3)
        self.salto_neto = ttk.Entry(left_frame, width=15)
        self.salto_neto.grid(row=1, column=1, padx=5, pady=3)
        
        ttk.Label(left_frame, text="Potencia Instalada (kW):").grid(row=2, column=0, sticky='e', padx=5, pady=3)
        self.potencia = ttk.Entry(left_frame, width=15)
        self.potencia.grid(row=2, column=1, padx=5, pady=3)
        
        ttk.Label(left_frame, text="Eficiencia Turbina:").grid(row=3, column=0, sticky='e', padx=5, pady=3)
        self.eficiencia = ttk.Entry(left_frame, width=15)
        self.eficiencia.grid(row=3, column=1, padx=5, pady=3)
        self.eficiencia.insert(0, "0.90")
        
        ttk.Label(left_frame, text="Tipo Turbina:").grid(row=4, column=0, sticky='e', padx=5, pady=3)
        self.tipo_turbina = ttk.Combobox(left_frame, width=13, state='readonly')
        self.tipo_turbina['values'] = ('Pelton', 'Francis', 'Kaplan')
        self.tipo_turbina.current(1)
        self.tipo_turbina.grid(row=4, column=1, padx=5, pady=3)
        
        # Botón Cargar Datos (ahora es menos necesario pero útil para forzar)
        ttk.Button(left_frame, text="🔄 Actualizar Datos", command=self.cargar_datos).grid(
            row=5, column=0, columnspan=2, pady=10
        )
        
        ttk.Separator(left_frame, orient='horizontal').grid(row=6, column=0, columnspan=2, sticky='ew', pady=10)
        
        ttk.Label(left_frame, text="ANÁLISIS", font=('Arial', 10, 'bold')).grid(
            row=7, column=0, columnspan=2, pady=5
        )
        
        ttk.Button(left_frame, text="Calcular Producción", command=self.calcular_produccion).grid(
            row=8, column=0, columnspan=2, pady=5
        )
        
        ttk.Button(left_frame, text="Análisis Estacionalidad", command=self.analizar_estacionalidad).grid(
            row=9, column=0, columnspan=2, pady=5
        )
        
        ttk.Button(left_frame, text="Calcular Ingresos", command=self.calcular_ingresos).grid(
            row=10, column=0, columnspan=2, pady=5
        )
        
        # Panel derecho
        right_frame = ttk.LabelFrame(self.frame, text="Resultados", padding=10)
        right_frame.grid(row=0, column=1, sticky='nsew', padx=5, pady=5)
        
        self.result_text = tk.Text(right_frame, height=10, width=60, font=('Courier', 9))
        self.result_text.pack(fill='x', pady=(0, 10))
        
        self.fig = Figure(figsize=(10, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=right_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(0, weight=1)
    
    def cargar_datos(self):
        """Carga datos desde el sistema compartido a los campos"""
        salto = self.datos.get('hidraulica', 'salto_neto')
        potencia = self.datos.get('hidraulica', 'potencia_electrica')
        ef = self.datos.get('turbina', 'eficiencia') # Usar eficiencia real de la turbina seleccionada
        if not ef:
            ef = self.datos.get('hidraulica', 'eficiencia_turbina')
            
        tipo = self.datos.get('turbina', 'tipo')
        
        if salto > 0:
            self.salto_neto.delete(0, tk.END)
            self.salto_neto.insert(0, str(salto))
        
        if potencia > 0:
            self.potencia.delete(0, tk.END)
            self.potencia.insert(0, str(potencia))
        
        if ef > 0:
            self.eficiencia.delete(0, tk.END)
            self.eficiencia.insert(0, str(ef))
        
        if tipo:
            try:
                idx = ['Pelton', 'Francis', 'Kaplan'].index(tipo)
                self.tipo_turbina.current(idx)
            except:
                pass
        
        # Opcional: Calcular automáticamente si tenemos todos los datos
        # self.calcular_produccion()
    
    def calcular_produccion(self):
        try:
            # Obtener caudales mensuales
            caudales = self.datos.get('caudales', 'mensuales')
            if not caudales or len(caudales) != 12:
                messagebox.showwarning("Advertencia", 
                    "Primero calcule los caudales en la pestaña correspondiente")
                return
            
            salto = float(self.salto_neto.get())
            potencia = float(self.potencia.get())
            ef = float(self.eficiencia.get())
            tipo = self.tipo_turbina.get()
            
            # Calcular
            self.resultado_base = self.produccion.calcular_produccion_mensual(
                caudales, salto, potencia, ef, tipo
            )
            
            # Mostrar resultados
            self.mostrar_resultados(self.resultado_base)
            
            # Graficar
            self.graficar_produccion(self.resultado_base)
            
        except ValueError:
            messagebox.showerror("Error", "Valores numéricos inválidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def mostrar_resultados(self, resultado):
        texto = """
╔══════════════════════════════════════════════════════════════════╗
║           PRODUCCIÓN MENSUAL DETALLADA                           ║
╚══════════════════════════════════════════════════════════════════╝

MES         CAUDAL  CARGA  EFIC   ENERGÍA    F.PLANTA
            (m³/s)   (%)    (%)    (MWh)       (%)
─────────────────────────────────────────────────────────────────
"""
        
        for r in resultado['mensual']:
            texto += f"{r['mes']:10} {r['caudal']:6.2f} {r['porcentaje_carga']:6.1f} {r['eficiencia']:6.1f} {r['energia_mensual']:8.1f} {r['factor_planta']:8.1f}\n"
        
        texto += f"""
─────────────────────────────────────────────────────────────────
ANUAL                                {resultado['anual']['energia_total']:8.1f} {resultado['anual']['factor_planta']:8.1f}

RESUMEN ANUAL:
─────────────
Energía Total:            {resultado['anual']['energia_total']:,.2f} MWh/año
Factor de Planta:         {resultado['anual']['factor_planta']:.1f}%
Horas Equivalentes:       {resultado['anual']['horas_equivalentes']:,.0f} h/año
Producción Promedio:      {resultado['anual']['produccion_promedio_mensual']:,.2f} MWh/mes
        """
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, texto)
    
    def graficar_produccion(self, resultado):
        self.fig.clear()
        
        ax1 = self.fig.add_subplot(2, 2, 1)
        ax2 = self.fig.add_subplot(2, 2, 2)
        ax3 = self.fig.add_subplot(2, 2, 3)
        ax4 = self.fig.add_subplot(2, 2, 4)
        
        meses = [r['mes'][:3] for r in resultado['mensual']]
        energias = [r['energia_mensual'] for r in resultado['mensual']]
        factores = [r['factor_planta'] for r in resultado['mensual']]
        eficiencias = [r['eficiencia'] for r in resultado['mensual']]
        caudales = [r['caudal'] for r in resultado['mensual']]
        
        # Energía mensual
        ax1.bar(meses, energias, color='#3498db', alpha=0.7)
        ax1.set_title('Energía Mensual', fontweight='bold')
        ax1.set_ylabel('Energía (MWh)')
        ax1.grid(True, alpha=0.3, axis='y')
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)
        
        # Factor de planta
        ax2.plot(meses, factores, 'o-', color='#2ecc71', linewidth=2, markersize=6)
        ax2.set_title('Factor de Planta Mensual', fontweight='bold')
        ax2.set_ylabel('Factor de Planta (%)')
        ax2.grid(True, alpha=0.3)
        plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45)
        
        # Eficiencia
        ax3.plot(meses, eficiencias, 's-', color='#f39c12', linewidth=2, markersize=6)
        ax3.set_title('Eficiencia Mensual', fontweight='bold')
        ax3.set_ylabel('Eficiencia (%)')
        ax3.grid(True, alpha=0.3)
        plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45)
        
        # Caudal
        ax4.bar(meses, caudales, color='#9b59b6', alpha=0.7)
        ax4.set_title('Caudal Mensual', fontweight='bold')
        ax4.set_ylabel('Caudal (m³/s)')
        ax4.grid(True, alpha=0.3, axis='y')
        plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45)
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def analizar_estacionalidad(self):
        if not self.resultado_base:
            messagebox.showwarning("Advertencia", "Primero calcule la producción")
            return
        
        analisis = self.produccion.analizar_estacionalidad(self.resultado_base)
        
        texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║           ANÁLISIS DE ESTACIONALIDAD                             ║
╚══════════════════════════════════════════════════════════════════╝

TEMPORADAS:
──────────
Alta:    {', '.join(analisis['temporada_alta'])}
Media:   {', '.join(analisis['temporada_media'])}
Baja:    {', '.join(analisis['temporada_baja'])}

ESTADÍSTICAS:
────────────
Mes Mayor Producción:     {analisis['mes_mayor_produccion']}
Energía Máxima:           {analisis['energia_maxima']:.2f} MWh

Mes Menor Producción:     {analisis['mes_menor_produccion']}
Energía Mínima:           {analisis['energia_minima']:.2f} MWh

Relación Máx/Mín:         {analisis['relacion_max_min']:.2f}
Coef. Variación:          {analisis['coeficiente_variacion']:.1f}%

CONCLUSIÓN:
──────────
{'Alta variabilidad estacional' if analisis['coeficiente_variacion'] > 50 else 'Variabilidad moderada'}
{'Considerar almacenamiento' if analisis['relacion_max_min'] > 3 else 'Producción relativamente estable'}
        """
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, texto)
    
    def calcular_ingresos(self):
        if not self.resultado_base:
            messagebox.showwarning("Advertencia", "Primero calcule la producción")
            return
        
        precio = self.datos.get('economico', 'precio_energia')
        if precio <= 0:
            precio = 0.08
        
        ingresos = self.produccion.calcular_ingresos_mensuales(
            self.resultado_base, precio
        )
        
        texto = f"""
╔══════════════════════════════════════════════════════════════════╗
║           INGRESOS MENSUALES                                     ║
╚══════════════════════════════════════════════════════════════════╝

Precio de Energía: ${precio:.4f} USD/kWh

MES         ENERGÍA    INGRESO
            (MWh)      (USD)
─────────────────────────────────────────
"""
        
        for ing in ingresos['mensual']:
            texto += f"{ing['mes']:10} {ing['energia']:8.1f}  ${ing['ingreso']:12,.2f}\n"
        
        texto += f"""
─────────────────────────────────────────
ANUAL                    ${ingresos['anual']['ingreso_total']:12,.2f}

Ingreso Promedio Mensual: ${ingresos['anual']['ingreso_promedio_mensual']:,.2f}
Precio Promedio:          ${ingresos['anual']['precio_promedio']:.4f} USD/kWh
        """
        
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, texto)

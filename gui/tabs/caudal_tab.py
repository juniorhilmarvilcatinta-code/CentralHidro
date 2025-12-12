import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
from core.caudal_calculator import CaudalCalculator

from core.datos_compartidos import DatosCompartidos

class CaudalTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.calculator = CaudalCalculator()
        self.datos = DatosCompartidos()
        self.caudales_data = []
        
        self.setup_ui()
        self.cargar_datos_existentes()
    
    def cargar_datos_existentes(self):
        """Carga datos si ya existen en el sistema compartido"""
        caudales = self.datos.get('caudales', 'mensuales')
        if caudales and len(caudales) == 12:
            meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
            for i, mes in enumerate(meses):
                if mes in self.caudal_entries:
                    self.caudal_entries[mes].delete(0, tk.END)
                    self.caudal_entries[mes].insert(0, str(caudales[i]))
            
            # Si hay datos, recalcular automáticamente para mostrar gráficas
            self.calcular_curva()

    def setup_ui(self):
        # Panel izquierdo - Entrada de datos
        left_frame = ttk.LabelFrame(self.frame, text="Datos de Entrada", padding=10)
        left_frame.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
        
        # Entrada manual de caudales
        ttk.Label(left_frame, text="Caudales Mensuales (m³/s):", font=('Arial', 10, 'bold')).grid(row=0, column=0, columnspan=2, pady=5)
        
        self.caudal_entries = {}
        meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
        
        for i, mes in enumerate(meses):
            row = i + 1
            ttk.Label(left_frame, text=f"{mes}:").grid(row=row, column=0, sticky='e', padx=5, pady=2)
            entry = ttk.Entry(left_frame, width=15)
            entry.grid(row=row, column=1, padx=5, pady=2)
            self.caudal_entries[mes] = entry
        
        # Botones
        btn_frame = ttk.Frame(left_frame)
        btn_frame.grid(row=13, column=0, columnspan=2, pady=10)
        
        ttk.Button(btn_frame, text="Cargar desde Archivo", command=self.cargar_archivo).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Calcular", command=self.calcular_curva).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar).pack(side='left', padx=5)
        
        # Datos de ejemplo
        ttk.Button(left_frame, text="Cargar Datos de Ejemplo", command=self.cargar_ejemplo).grid(row=14, column=0, columnspan=2, pady=5)
        
        # Panel derecho - Gráficas
        right_frame = ttk.LabelFrame(self.frame, text="Visualización", padding=10)
        right_frame.grid(row=0, column=1, sticky='nsew', padx=5, pady=5)
        
        # Crear figura de matplotlib
        self.fig = Figure(figsize=(10, 8))
        self.canvas = FigureCanvasTkAgg(self.fig, master=right_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Resultados
        result_frame = ttk.LabelFrame(self.frame, text="Resultados", padding=10)
        result_frame.grid(row=1, column=0, columnspan=2, sticky='ew', padx=5, pady=5)
        
        self.result_text = tk.Text(result_frame, height=6, width=80, font=('Courier', 9))
        self.result_text.pack(fill='both', expand=True)
        
        # Configurar grid
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(0, weight=1)
    
    def cargar_ejemplo(self):
        # Datos de ejemplo de la imagen
        datos_ejemplo = {
            'Ene': '43.07', 'Feb': '124.10', 'Mar': '140.62',
            'Abr': '77.83', 'May': '31.33', 'Jun': '18.73',
            'Jul': '17.71', 'Ago': '13.52', 'Sep': '15.10',
            'Oct': '21.04', 'Nov': '40.82', 'Dic': '62.89'
        }
        
        for mes, valor in datos_ejemplo.items():
            self.caudal_entries[mes].delete(0, tk.END)
            self.caudal_entries[mes].insert(0, valor)
        
        messagebox.showinfo("Éxito", "Datos de ejemplo cargados correctamente")
    
    def cargar_archivo(self):
        filename = filedialog.askopenfilename(
            title="Seleccionar archivo de caudales",
            filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx"), ("All files", "*.*")]
        )
        if filename:
            try:
                self.calculator.cargar_datos(filename)
                messagebox.showinfo("Éxito", "Datos cargados correctamente")
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar archivo: {str(e)}")
    
    def calcular_curva(self):
        try:
            # Obtener caudales de las entradas
            caudales = []
            for mes, entry in self.caudal_entries.items():
                valor = entry.get().strip()
                if valor:
                    caudales.append(float(valor))
            
            if len(caudales) < 12:
                messagebox.showwarning("Advertencia", "Por favor ingrese los 12 meses de caudales")
                return
            
            # Calcular curva de duración
            self.calculator.set_caudales_mensuales(caudales)
            curva_duracion = self.calculator.calcular_curva_duracion()
            
            # Calcular estadísticas
            stats = self.calculator.calcular_estadisticas()
            
            # Graficar
            self.graficar_resultados(caudales, curva_duracion, stats)
            
            # Mostrar resultados
            self.mostrar_resultados(stats, curva_duracion)
            
            # --- GUARDAR EN DATOS COMPARTIDOS ---
            # Esto permite que otras pestañas (como Producción) accedan a los datos
            idx_50 = len(curva_duracion) // 2
            q_diseno = curva_duracion[idx_50]
            
            self.datos.set_seccion('caudales', {
                'mensuales': caudales,
                'caudal_diseno': q_diseno,
                'caudal_max': stats['max'],
                'caudal_min': stats['min'],
                'caudal_promedio': stats['promedio']
            })
            
            # También actualizar el caudal de diseño en la sección hidráulica si no está definido
            if self.datos.get('hidraulica', 'caudal') == 0:
                self.datos.set('hidraulica', 'caudal', q_diseno)
            
        except ValueError as e:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error en el cálculo: {str(e)}")
    
    def graficar_resultados(self, caudales, curva_duracion, stats):
        self.fig.clear()
        
        # Crear subplots
        ax1 = self.fig.add_subplot(2, 2, 1)
        ax2 = self.fig.add_subplot(2, 2, 2)
        ax3 = self.fig.add_subplot(2, 1, 2)
        
        # Gráfica 1: Caudales mensuales
        meses = ['E', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D']
        ax1.bar(meses, caudales, color='#3498db', alpha=0.7)
        ax1.set_title('Caudales Mensuales', fontweight='bold')
        ax1.set_ylabel('Caudal (m³/s)')
        ax1.grid(True, alpha=0.3)
        
        # Gráfica 2: Estadísticas
        stats_labels = ['Máximo', 'Promedio', 'Mínimo']
        stats_values = [stats['max'], stats['promedio'], stats['min']]
        colors = ['#e74c3c', '#f39c12', '#2ecc71']
        ax2.barh(stats_labels, stats_values, color=colors, alpha=0.7)
        ax2.set_title('Estadísticas de Caudal', fontweight='bold')
        ax2.set_xlabel('Caudal (m³/s)')
        ax2.grid(True, alpha=0.3, axis='x')
        
        # Gráfica 3: Curva de duración
        duracion_pct = np.linspace(0, 100, len(curva_duracion))
        ax3.plot(duracion_pct, curva_duracion, 'b-', linewidth=2)
        ax3.fill_between(duracion_pct, curva_duracion, alpha=0.3)
        ax3.set_title('Curva de Duración de Caudales', fontweight='bold', fontsize=12)
        ax3.set_xlabel('Probabilidad de Excedencia (%)')
        ax3.set_ylabel('Caudal (m³/s)')
        ax3.grid(True, alpha=0.3)
        
        # Marcar caudal de diseño (50% probabilidad)
        idx_50 = len(curva_duracion) // 2
        q_diseno = curva_duracion[idx_50]
        ax3.axhline(y=q_diseno, color='r', linestyle='--', label=f'Q diseño = {q_diseno:.2f} m³/s')
        ax3.axvline(x=50, color='r', linestyle='--', alpha=0.5)
        ax3.legend()
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def mostrar_resultados(self, stats, curva_duracion):
        self.result_text.delete(1.0, tk.END)
        
        # Caudal de diseño (50% probabilidad)
        idx_50 = len(curva_duracion) // 2
        q_diseno = curva_duracion[idx_50]
        
        resultado = f"""
╔══════════════════════════════════════════════════════════════════╗
║              RESULTADOS DEL ANÁLISIS DE CAUDALES                 ║
╚══════════════════════════════════════════════════════════════════╝

Caudal Máximo:           {stats['max']:.2f} m³/s
Caudal Promedio:         {stats['promedio']:.2f} m³/s
Caudal Mínimo:           {stats['min']:.2f} m³/s
Desviación Estándar:     {stats['std']:.2f} m³/s

Caudal de Diseño (50%):  {q_diseno:.2f} m³/s
Rango:                   {stats['max'] - stats['min']:.2f} m³/s
        """
        
        self.result_text.insert(1.0, resultado)
    
    def limpiar(self):
        for entry in self.caudal_entries.values():
            entry.delete(0, tk.END)
        self.result_text.delete(1.0, tk.END)
        self.fig.clear()
        self.canvas.draw()

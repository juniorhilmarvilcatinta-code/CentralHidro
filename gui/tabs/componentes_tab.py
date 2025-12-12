import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle, FancyBboxPatch, Polygon
import numpy as np
from gui.visualizador_3d import abrir_visualizador_3d

class ComponentesTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.setup_ui()
        
        # Conexión a datos compartidos
        from core.datos_compartidos import DatosCompartidos
        self.datos = DatosCompartidos()
        self.datos.agregar_observador(self.on_datos_actualizados)
        self.cargar_datos_compartidos()
    
    def setup_ui(self):
        # Panel izquierdo - Componentes
        left_frame = ttk.LabelFrame(self.frame, text="Componentes de la Central", padding=10)
        left_frame.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
        
        # Notebook para diferentes componentes
        self.comp_notebook = ttk.Notebook(left_frame)
        self.comp_notebook.pack(fill='both', expand=True)
        
        # Pestaña Presa
        presa_frame = ttk.Frame(self.comp_notebook, padding=10)
        self.comp_notebook.add(presa_frame, text='Presa')
        self.setup_presa_tab(presa_frame)
        
        # Pestaña Toma
        toma_frame = ttk.Frame(self.comp_notebook, padding=10)
        self.comp_notebook.add(toma_frame, text='Toma de Agua')
        self.setup_toma_tab(toma_frame)
        
        # Pestaña Tubería
        tuberia_frame = ttk.Frame(self.comp_notebook, padding=10)
        self.comp_notebook.add(tuberia_frame, text='Tubería Forzada')
        self.setup_tuberia_tab(tuberia_frame)
        
        # Pestaña Casa de Máquinas
        casa_frame = ttk.Frame(self.comp_notebook, padding=10)
        self.comp_notebook.add(casa_frame, text='Casa de Máquinas')
        self.setup_casa_tab(casa_frame)
        
        # Panel derecho - Visualización
        right_frame = ttk.LabelFrame(self.frame, text="Esquema de la Central", padding=10)
        right_frame.grid(row=0, column=1, sticky='nsew', padx=5, pady=5)
        
        # Botón para generar esquema
        ttk.Button(right_frame, text="Generar Esquema Completo", 
                  command=self.generar_esquema).pack(pady=5)
        
        # Canvas para dibujo
        self.fig = Figure(figsize=(10, 8))
        self.canvas = FigureCanvasTkAgg(self.fig, master=right_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Configurar grid
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(0, weight=1)
    
    def setup_presa_tab(self, parent):
        ttk.Label(parent, text="DIMENSIONES DE LA PRESA", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, columnspan=2, pady=5
        )
        
        ttk.Label(parent, text="Altura (m):").grid(row=1, column=0, sticky='e', padx=5, pady=3)
        self.presa_altura = ttk.Entry(parent, width=15)
        self.presa_altura.grid(row=1, column=1, padx=5, pady=3)
        self.presa_altura.insert(0, "50")
        
        ttk.Label(parent, text="Longitud Corona (m):").grid(row=2, column=0, sticky='e', padx=5, pady=3)
        self.presa_longitud = ttk.Entry(parent, width=15)
        self.presa_longitud.grid(row=2, column=1, padx=5, pady=3)
        self.presa_longitud.insert(0, "200")
        
        ttk.Label(parent, text="Tipo:").grid(row=3, column=0, sticky='e', padx=5, pady=3)
        self.presa_tipo = ttk.Combobox(parent, width=13, state='readonly')
        self.presa_tipo['values'] = ('Gravedad', 'Arco', 'Contrafuerte', 'Tierra')
        self.presa_tipo.current(0)
        self.presa_tipo.grid(row=3, column=1, padx=5, pady=3)
        
        ttk.Label(parent, text="Volumen Embalse (Mm³):").grid(row=4, column=0, sticky='e', padx=5, pady=3)
        self.presa_volumen = ttk.Entry(parent, width=15)
        self.presa_volumen.grid(row=4, column=1, padx=5, pady=3)
        self.presa_volumen.insert(0, "100")
        
        # Botón para visualizar presa en 3D
        ttk.Button(parent, text="🏗️ Ver Presa en 3D", 
                  command=self.abrir_visualizador_presa,
                  style='Primary.TButton').grid(
            row=5, column=0, columnspan=2, pady=15
        )
    
    def setup_toma_tab(self, parent):
        ttk.Label(parent, text="TOMA DE AGUA", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, columnspan=2, pady=5
        )
        
        ttk.Label(parent, text="Tipo:").grid(row=1, column=0, sticky='e', padx=5, pady=3)
        self.toma_tipo = ttk.Combobox(parent, width=13, state='readonly')
        self.toma_tipo['values'] = ('Lateral', 'Frontal', 'Torre', 'Sumergida')
        self.toma_tipo.current(0)
        self.toma_tipo.grid(row=1, column=1, padx=5, pady=3)
        
        ttk.Label(parent, text="Ancho (m):").grid(row=2, column=0, sticky='e', padx=5, pady=3)
        self.toma_ancho = ttk.Entry(parent, width=15)
        self.toma_ancho.grid(row=2, column=1, padx=5, pady=3)
        self.toma_ancho.insert(0, "3")
        
        ttk.Label(parent, text="Alto (m):").grid(row=3, column=0, sticky='e', padx=5, pady=3)
        self.toma_alto = ttk.Entry(parent, width=15)
        self.toma_alto.grid(row=3, column=1, padx=5, pady=3)
        self.toma_alto.insert(0, "2.5")
        
        ttk.Label(parent, text="Rejillas:").grid(row=4, column=0, sticky='e', padx=5, pady=3)
        self.toma_rejillas = ttk.Combobox(parent, width=13, state='readonly')
        self.toma_rejillas['values'] = ('Gruesas', 'Finas', 'Ambas')
        self.toma_rejillas.current(2)
        self.toma_rejillas.grid(row=4, column=1, padx=5, pady=3)
    
    def setup_tuberia_tab(self, parent):
        ttk.Label(parent, text="TUBERÍA FORZADA", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, columnspan=2, pady=5
        )
        
        ttk.Label(parent, text="Material:").grid(row=1, column=0, sticky='e', padx=5, pady=3)
        self.tub_material = ttk.Combobox(parent, width=13, state='readonly')
        self.tub_material['values'] = ('Acero', 'PEAD', 'Hormigón', 'FRP')
        self.tub_material.current(0)
        self.tub_material.grid(row=1, column=1, padx=5, pady=3)
        
        ttk.Label(parent, text="Diámetro (m):").grid(row=2, column=0, sticky='e', padx=5, pady=3)
        self.tub_diametro = ttk.Entry(parent, width=15)
        self.tub_diametro.grid(row=2, column=1, padx=5, pady=3)
        self.tub_diametro.insert(0, "1.2")
        
        ttk.Label(parent, text="Espesor (mm):").grid(row=3, column=0, sticky='e', padx=5, pady=3)
        self.tub_espesor = ttk.Entry(parent, width=15)
        self.tub_espesor.grid(row=3, column=1, padx=5, pady=3)
        self.tub_espesor.insert(0, "12")
        
        ttk.Label(parent, text="Longitud (m):").grid(row=4, column=0, sticky='e', padx=5, pady=3)
        self.tub_longitud = ttk.Entry(parent, width=15)
        self.tub_longitud.grid(row=4, column=1, padx=5, pady=3)
        self.tub_longitud.insert(0, "500")
        
        ttk.Label(parent, text="Bloques Anclaje:").grid(row=5, column=0, sticky='e', padx=5, pady=3)
        self.tub_bloques = ttk.Entry(parent, width=15)
        self.tub_bloques.grid(row=5, column=1, padx=5, pady=3)
        self.tub_bloques.insert(0, "5")
    
    def setup_casa_tab(self, parent):
        ttk.Label(parent, text="CASA DE MÁQUINAS", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, columnspan=2, pady=5
        )
        
        ttk.Label(parent, text="Tipo:").grid(row=1, column=0, sticky='e', padx=5, pady=3)
        self.casa_tipo = ttk.Combobox(parent, width=13, state='readonly')
        self.casa_tipo['values'] = ('Superficie', 'Subterránea', 'Semi-enterrada')
        self.casa_tipo.current(0)
        self.casa_tipo.grid(row=1, column=1, padx=5, pady=3)
        
        ttk.Label(parent, text="Largo (m):").grid(row=2, column=0, sticky='e', padx=5, pady=3)
        self.casa_largo = ttk.Entry(parent, width=15)
        self.casa_largo.grid(row=2, column=1, padx=5, pady=3)
        self.casa_largo.insert(0, "30")
        
        ttk.Label(parent, text="Ancho (m):").grid(row=3, column=0, sticky='e', padx=5, pady=3)
        self.casa_ancho = ttk.Entry(parent, width=15)
        self.casa_ancho.grid(row=3, column=1, padx=5, pady=3)
        self.casa_ancho.insert(0, "15")
        
        ttk.Label(parent, text="Alto (m):").grid(row=4, column=0, sticky='e', padx=5, pady=3)
        self.casa_alto = ttk.Entry(parent, width=15)
        self.casa_alto.grid(row=4, column=1, padx=5, pady=3)
        self.casa_alto.insert(0, "12")
        
        ttk.Label(parent, text="Nº Unidades:").grid(row=5, column=0, sticky='e', padx=5, pady=3)
        self.casa_unidades = ttk.Entry(parent, width=15)
        self.casa_unidades.grid(row=5, column=1, padx=5, pady=3)
        self.casa_unidades.insert(0, "2")
    
    def generar_esquema(self):
        self.fig.clear()
        ax = self.fig.add_subplot(111)
        
        # Configurar el eje
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Dibujar componentes
        self.dibujar_presa(ax)
        self.dibujar_embalse(ax)
        self.dibujar_toma(ax)
        self.dibujar_tuberia(ax)
        self.dibujar_casa_maquinas(ax)
        self.dibujar_canal_descarga(ax)
        
        # Añadir título
        ax.text(50, 95, 'Esquema de Central Hidroeléctrica', 
               ha='center', fontsize=14, fontweight='bold')
        
        # Leyenda
        self.agregar_leyenda(ax)
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def dibujar_presa(self, ax):
        # Presa (trapecio)
        presa = Polygon([(15, 70), (15, 40), (20, 40), (20, 70)], 
                       facecolor='#7f8c8d', edgecolor='black', linewidth=2)
        ax.add_patch(presa)
        ax.text(17.5, 35, 'PRESA', ha='center', fontsize=8, fontweight='bold')
    
    def dibujar_embalse(self, ax):
        # Embalse (agua)
        embalse = Rectangle((5, 60), 10, 10, facecolor='#3498db', 
                           edgecolor='#2980b9', linewidth=1, alpha=0.6)
        ax.add_patch(embalse)
        ax.text(10, 65, 'Embalse', ha='center', fontsize=8, color='white', fontweight='bold')
    
    def dibujar_toma(self, ax):
        # Toma de agua
        toma = Rectangle((20, 55), 5, 5, facecolor='#95a5a6', 
                        edgecolor='black', linewidth=1.5)
        ax.add_patch(toma)
        ax.text(22.5, 57.5, 'Toma', ha='center', fontsize=7)
    
    def dibujar_tuberia(self, ax):
        # Tubería forzada (línea diagonal)
        ax.plot([25, 60], [57, 25], 'k-', linewidth=4, label='Tubería Forzada')
        ax.plot([25, 60], [57, 25], color='#34495e', linewidth=3)
        
        # Bloques de anclaje
        for i in range(5):
            x = 25 + i * 7
            y = 57 - i * 6.4
            ax.plot(x, y, 'rs', markersize=6)
    
    def dibujar_casa_maquinas(self, ax):
        # Casa de máquinas
        casa = FancyBboxPatch((60, 15), 20, 15, boxstyle="round,pad=0.5",
                             facecolor='#e67e22', edgecolor='black', linewidth=2)
        ax.add_patch(casa)
        ax.text(70, 27, 'CASA DE', ha='center', fontsize=9, fontweight='bold')
        ax.text(70, 24, 'MÁQUINAS', ha='center', fontsize=9, fontweight='bold')
        
        # Turbina (círculo)
        turbina = plt.Circle((70, 20), 2, facecolor='#c0392b', edgecolor='black', linewidth=1.5)
        ax.add_patch(turbina)
        ax.text(70, 20, 'T', ha='center', va='center', fontsize=10, 
               color='white', fontweight='bold')
    
    def dibujar_canal_descarga(self, ax):
        # Canal de descarga
        canal = Rectangle((80, 10), 15, 5, facecolor='#3498db', 
                         edgecolor='#2980b9', linewidth=1, alpha=0.5)
        ax.add_patch(canal)
        ax.text(87.5, 12.5, 'Canal Descarga', ha='center', fontsize=7)
        
        # Flecha de flujo
        ax.arrow(85, 12.5, 8, 0, head_width=1, head_length=1, 
                fc='blue', ec='blue', alpha=0.7)
    
    def agregar_leyenda(self, ax):
        # Información de componentes
        info_y = 8
        componentes = [
            f"Presa: {self.presa_tipo.get()} - {self.presa_altura.get()} m",
            f"Tubería: {self.tub_material.get()} Ø{self.tub_diametro.get()} m",
            f"Casa Máquinas: {self.casa_unidades.get()} unidades"
        ]
        
        for i, comp in enumerate(componentes):
            ax.text(5, info_y - i*3, comp, fontsize=7, 
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    
    def cargar_datos_compartidos(self):
        """Carga dimensiones desde cálculos civiles e hidráulicos"""
        try:
            # Presa
            h_presa = self.datos.get('civil_presa', 'altura')
            w_presa = self.datos.get('civil_presa', 'base') # Usamos base aprox como referencia
            
            if h_presa:
                self.presa_altura.delete(0, tk.END)
                self.presa_altura.insert(0, str(h_presa))
            
            # Tubería
            d_tub = self.datos.get('hidraulica', 'diametro_tuberia')
            l_tub = self.datos.get('hidraulica', 'longitud_tuberia')
            
            if d_tub:
                self.tub_diametro.delete(0, tk.END)
                self.tub_diametro.insert(0, str(d_tub))
            
            if l_tub:
                self.tub_longitud.delete(0, tk.END)
                self.tub_longitud.insert(0, str(l_tub))
                
            # Casa máquinas (estimación básica según unidades)
            n_unidades = self.datos.get('turbina', 'numero_unidades')
            if n_unidades:
                self.casa_unidades.delete(0, tk.END)
                self.casa_unidades.insert(0, str(n_unidades))
                
        except Exception:
            pass

    def on_datos_actualizados(self, seccion, clave, valor):
        pass
            
    def abrir_visualizador_presa(self):
        """Abre el visualizador 3D mostrando la presa"""
        try:
            ventana = abrir_visualizador_3d(self.frame.winfo_toplevel())
            # Pasar parámetros reales si existen
            h_presa = float(self.presa_altura.get())
            ventana.configurar_presa(altura=h_presa)
            ventana.mostrar_presa()
        except Exception as e:
            messagebox.showerror("Error", f"Error al abrir visualizador 3D:\n{str(e)}")

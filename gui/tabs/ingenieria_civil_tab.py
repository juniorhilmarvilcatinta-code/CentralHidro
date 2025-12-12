
import tkinter as tk
from tkinter import ttk, messagebox
from core.ingenieria_civil import GeotecniaCalculator, PresaDesign, TuberiaDesign
from core.datos_compartidos import DatosCompartidos

class IngenieriaCivilTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.geotecnia_calc = GeotecniaCalculator()
        self.presa_calc = PresaDesign()
        self.tuberia_calc = TuberiaDesign()
        self.datos = DatosCompartidos()
        
        self.setup_ui()
        
    def setup_ui(self):
        # Layout principal
        main_layout = ttk.PanedWindow(self.frame, orient=tk.HORIZONTAL)
        main_layout.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Panel Izquierdo (Inputs)
        left_panel = ttk.Frame(main_layout)
        main_layout.add(left_panel, weight=1)
        
        # Notebook interno para separar áreas civiles
        self.civil_notebook = ttk.Notebook(left_panel)
        self.civil_notebook.pack(fill='both', expand=True)
        
        # --- SUB-TAB GEOTECNIA ---
        geo_frame = ttk.Frame(self.civil_notebook, padding=10)
        self.civil_notebook.add(geo_frame, text='Geotecnia')
        self.setup_geotecnia(geo_frame)
        
        # --- SUB-TAB PRESA ---
        presa_frame = ttk.Frame(self.civil_notebook, padding=10)
        self.civil_notebook.add(presa_frame, text='Estabilidad Presa')
        self.setup_presa(presa_frame)
        
        # --- SUB-TAB TUBERÍA ---
        tub_frame = ttk.Frame(self.civil_notebook, padding=10)
        self.civil_notebook.add(tub_frame, text='Espesor Tubería')
        self.setup_tuberia(tub_frame)
        
        # Panel Derecho (Resultados generales o gráficos futuros)
        right_panel = ttk.LabelFrame(main_layout, text="Resultados del Análisis", padding=10)
        main_layout.add(right_panel, weight=1)
        
        self.results_text = tk.Text(right_panel, wrap=tk.WORD, width=40)
        self.results_text.pack(fill='both', expand=True)
        
    def setup_geotecnia(self, parent):
        ttk.Label(parent, text="Cálculo de Capacidad Portante (Terzaghi)", font=('bold')).grid(row=0, column=0, columnspan=2, pady=10)
        
        self.geo_entries = {}
        fields = [
            ("Cohesión (kPa)", "10"),
            ("Ángulo Fricción (°)", "30"),
            ("Peso Esp. Suelo (kN/m³)", "18"),
            ("Ancho Zapata (m)", "2.0"),
            ("Prof. Desplante (m)", "1.5")
        ]
        
        for i, (label, default) in enumerate(fields):
            ttk.Label(parent, text=label).grid(row=i+1, column=0, sticky='e', padx=5, pady=2)
            entry = ttk.Entry(parent, width=15)
            entry.insert(0, default)
            entry.grid(row=i+1, column=1, padx=5, pady=2)
            self.geo_entries[label] = entry
            
        ttk.Button(parent, text="Calcular Capacidad", command=self.calcular_geotecnia, style='Success.TButton').grid(row=len(fields)+1, column=0, columnspan=2, pady=15)

    def setup_presa(self, parent):
        ttk.Label(parent, text="Estabilidad Presa Gravedad", font=('bold')).grid(row=0, column=0, columnspan=2, pady=10)
        
        self.presa_entries = {}
        fields = [
            ("Altura Presa (m)", "20"),
            ("Ancho Base (m)", "15"),
            ("Peso Propio (kN)", "5000"),
            ("Cohesión Base (kPa)", "50"),
            ("Fricción Base (°)", "35")
        ]
        
        for i, (label, default) in enumerate(fields):
            ttk.Label(parent, text=label).grid(row=i+1, column=0, sticky='e', padx=5, pady=2)
            entry = ttk.Entry(parent, width=15)
            entry.insert(0, default)
            entry.grid(row=i+1, column=1, padx=5, pady=2)
            self.presa_entries[label] = entry
            
        ttk.Button(parent, text="Verificar Estabilidad", command=self.calcular_presa, style='Success.TButton').grid(row=len(fields)+1, column=0, columnspan=2, pady=15)

    def setup_tuberia(self, parent):
        ttk.Label(parent, text="Cálculo Espesor Penstock (Barlow)", font=('bold')).grid(row=0, column=0, columnspan=2, pady=10)
        
        self.tub_entries = {}
        fields = [
            ("Presión Máx (mca)", "150"),
            ("Diámetro (mm)", "1200"),
            ("Esfuerzo Adm. (MPa)", "140")
        ]
        
        for i, (label, default) in enumerate(fields):
            ttk.Label(parent, text=label).grid(row=i+1, column=0, sticky='e', padx=5, pady=2)
            entry = ttk.Entry(parent, width=15)
            entry.insert(0, default)
            entry.grid(row=i+1, column=1, padx=5, pady=2)
            self.tub_entries[label] = entry
            
        ttk.Button(parent, text="Calcular Espesor", command=self.calcular_tuberia, style='Success.TButton').grid(row=len(fields)+1, column=0, columnspan=2, pady=15)

    def calcular_geotecnia(self):
        try:
            c = float(self.geo_entries["Cohesión (kPa)"].get())
            phi = float(self.geo_entries["Ángulo Fricción (°)"].get())
            gamma = float(self.geo_entries["Peso Esp. Suelo (kN/m³)"].get())
            B = float(self.geo_entries["Ancho Zapata (m)"].get())
            Df = float(self.geo_entries["Prof. Desplante (m)"].get())
            
            q_adm = self.geotecnia_calc.capacidad_portante_terzaghi(c, phi, gamma, B, Df)
            
            # Guardar en datos compartidos
            self.datos.set_seccion('civil_geotecnia', {
                'cohesion': c, 'phi': phi, 'gamma': gamma,
                'ancho_zapata': B, 'q_admisible': q_adm
            })

            self.mostrar_resultados("GEOTECNIA - CAPACIDAD PORTANTE", 
                                   f"Capacidad Admisible del Suelo (q_adm):\n{q_adm:.2f} kPa")
        except ValueError:
            messagebox.showerror("Error", "Revise los valores numéricos")

    def calcular_presa(self):
        try:
            h = float(self.presa_entries["Altura Presa (m)"].get())
            base = float(self.presa_entries["Ancho Base (m)"].get())
            peso = float(self.presa_entries["Peso Propio (kN)"].get())
            c = float(self.presa_entries["Cohesión Base (kPa)"].get())
            phi = float(self.presa_entries["Fricción Base (°)"].get())
            
            res = self.presa_calc.estabilidad_gravedad(h, base, peso, c, phi)
            
            txt = f"FS Volcamiento: {res['FS_Volcamiento']} (Min 1.5)\n"
            txt += f"FS Deslizamiento: {res['FS_Deslizamiento']} (Min 1.5)\n"
            txt += f"ESTADO: {'✅ ESTABLE' if res['Estable'] else '❌ INESTABLE'}"
            
            # Guardar en datos compartidos
            self.datos.set_seccion('civil_presa', {
                'altura': h, 'base': base, 'peso': peso,
                'fs_volcamiento': res['FS_Volcamiento'],
                'fs_deslizamiento': res['FS_Deslizamiento'],
                'es_estable': res['Estable']
            })

            self.mostrar_resultados("ESTABILIDAD DE PRESA", txt)
        except ValueError:
            messagebox.showerror("Error", "Revise los valores numéricos")

    def calcular_tuberia(self):
        try:
            p = float(self.tub_entries["Presión Máx (mca)"].get())
            d = float(self.tub_entries["Diámetro (mm)"].get())
            s = float(self.tub_entries["Esfuerzo Adm. (MPa)"].get())
            
            t = self.tuberia_calc.espesor_penstock(p, d, s)
            
            t = self.tuberia_calc.espesor_penstock(p, d, s)
            
            # Guardar en datos compartidos
            self.datos.set_seccion('civil_tuberia', {
                'presion_max': p, 'diametro': d, 'esfuerzo_adm': s,
                'espesor_calc': t
            })

            self.mostrar_resultados("ESPESOR DE TUBERÍA", 
                                   f"Espesor Recomendado (incl. corrosión):\n{t} mm")
        except ValueError:
            messagebox.showerror("Error", "Revise los valores numéricos")

    def mostrar_resultados(self, titulo, contenido):
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, f"=== {titulo} ===\n\n")
        self.results_text.insert(tk.END, contenido)

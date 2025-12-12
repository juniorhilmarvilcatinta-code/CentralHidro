
import tkinter as tk
from tkinter import ttk
from core.seguridad_y_ambiente import SeguridadAmbienteManager
from core.gestion_proyecto import GestionProyecto
from core.datos_compartidos import DatosCompartidos

class GestionTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.env_mgr = SeguridadAmbienteManager()
        self.proj_mgr = GestionProyecto()
        self.datos = DatosCompartidos()
        self.setup_ui()
        
    def setup_ui(self):
        notebook = ttk.Notebook(self.frame)
        notebook.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Tab Ambiente/Seguridad
        env_frame = ttk.Frame(notebook, padding=10)
        notebook.add(env_frame, text="Ambiente y Seguridad")
        self.setup_env_tab(env_frame)
        
        # Tab Gestión Proyecto
        proj_frame = ttk.Frame(notebook, padding=10)
        notebook.add(proj_frame, text="Gestión de Proyecto")
        self.setup_proj_tab(proj_frame)
        
    def setup_env_tab(self, parent):
        # Inputs Ambiental
        lf = ttk.LabelFrame(parent, text="Evaluación Impacto Ambiental (Preliminar)")
        lf.pack(fill='x', pady=5)
        
        fields = [
            ("Caudal Ecológico (%)", "15"),
            ("Área Inundada (ha)", "50"),
            ("Población Afectada", "0")
        ]
        self.env_entries = {}
        for i, (l, d) in enumerate(fields):
            ttk.Label(lf, text=l).grid(row=i, column=0, padx=5, pady=2)
            e = ttk.Entry(lf)
            e.insert(0, d)
            e.grid(row=i, column=1, padx=5, pady=2)
            self.env_entries[l] = e
            
        ttk.Button(lf, text="Evaluar Impacto", command=self.calc_env, style='Success.TButton').grid(row=len(fields), columnspan=2, pady=5)
        
        # Inputs Seguridad (Vertedero)
        lf2 = ttk.LabelFrame(parent, text="Dimensionamiento Vertedero (Seguridad)")
        lf2.pack(fill='x', pady=5)
        
        ttk.Label(lf2, text="Caudal Crecida (m³/s):").grid(row=0, column=0)
        self.q_crecida = ttk.Entry(lf2)
        self.q_crecida.insert(0, "50")
        self.q_crecida.grid(row=0, column=1)
        
        ttk.Label(lf2, text="Longitud Cresta (m):").grid(row=1, column=0)
        self.l_cresta = ttk.Entry(lf2)
        self.l_cresta.insert(0, "10")
        self.l_cresta.grid(row=1, column=1)
        
        ttk.Button(lf2, text="Calcular Carga H", command=self.calc_vertedero, style='Success.TButton').grid(row=2, columnspan=2, pady=5)
        
        self.env_result = tk.Text(parent, height=10)
        self.env_result.pack(fill='x', pady=5)

    def setup_proj_tab(self, parent):
        # Cronograma
        lf = ttk.LabelFrame(parent, text="Planificación y Costos")
        lf.pack(fill='both', expand=True)
        
        ttk.Label(lf, text="Fecha Inicio (YYYY-MM-DD):").grid(row=0, column=0)
        self.fecha_ini = ttk.Entry(lf)
        self.fecha_ini.insert(0, "2025-01-01")
        self.fecha_ini.grid(row=0, column=1)
        
        ttk.Label(lf, text="Potencia Proyecto (MW):").grid(row=1, column=0)
        self.potencia_mw = ttk.Entry(lf)
        self.potencia_mw.insert(0, "5.0")
        self.potencia_mw.grid(row=1, column=1)
        
        ttk.Button(lf, text="Generar Plan y Costos", command=self.calc_project, style='Success.TButton').grid(row=2, columnspan=2, pady=10)
        
        self.proj_result = tk.Text(parent)
        self.proj_result.pack(fill='both', expand=True)

    def calc_env(self):
        try:
            ce = float(self.env_entries["Caudal Ecológico (%)"].get())
            ai = float(self.env_entries["Área Inundada (ha)"].get())
            pa = int(self.env_entries["Población Afectada"].get())
            
            res = self.env_mgr.evaluar_impacto_ambiental(ce, ai, pa)
            
            # Guardar
            self.datos.set_seccion('gestion_ambiental', res)

            self.env_result.delete(1.0, tk.END)
            self.env_result.insert(tk.END, f"Nivel Impacto: {res['Nivel_Impacto']}\n")
            self.env_result.insert(tk.END, "Recomendaciones:\n- " + "\n- ".join(res['Recomendaciones']))
        except:
            pass

    def calc_vertedero(self):
        try:
            q = float(self.q_crecida.get())
            l = float(self.l_cresta.get())
            res = self.env_mgr.dimensionar_vertedero(q, l)
            
            # Guardar
            self.datos.set_seccion('gestion_seguridad', res)

            self.env_result.insert(tk.END, f"\n\nVERTEDERO: Carga de agua H = {res['Carga_H_sobre_vertedero']} m")
        except:
            pass

    def calc_project(self):
        try:
            fecha = self.fecha_ini.get()
            mw = float(self.potencia_mw.get())
            
            # Cronograma
            fases = self.proj_mgr.generar_cronograma_fases(fecha)
            fases = self.proj_mgr.generar_cronograma_fases(fecha)
            costs = self.proj_mgr.estimar_costos_capex(mw)
            
            # Guardar
            self.datos.set_seccion('gestion_cronograma', {'fases': fases})
            self.datos.set_seccion('gestion_capex', costs)

            self.proj_result.delete(1.0, tk.END)
            self.proj_result.insert(tk.END, "=== CRONOGRAMA PRELIMINAR ===\n")
            for f in fases:
                self.proj_result.insert(tk.END, f"{f['Fase']}: {f['Inicio']} -> {f['Fin']}\n")
                
            self.proj_result.insert(tk.END, "\n=== ESTIMACIÓN CAPEX (USD) ===\n")
            for k, v in costs.items():
                self.proj_result.insert(tk.END, f"{k}: ${v:,.2f}\n")
                
        except:
            pass

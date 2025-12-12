
import tkinter as tk
from tkinter import ttk, messagebox
from core.electromecanica import ElectromecanicaCalculator
from core.datos_compartidos import DatosCompartidos

class ElectromecanicaTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.electro_calc = ElectromecanicaCalculator()
        self.datos = DatosCompartidos()
        self.setup_ui()
        
    def setup_ui(self):
        # Layout de 2 columnas
        col1 = ttk.Frame(self.frame)
        col1.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        
        col2 = ttk.Frame(self.frame)
        col2.pack(side='right', fill='both', expand=True, padx=10, pady=10)
        
        # --- Generador ---
        gen_group = ttk.LabelFrame(col1, text="Dimensionamiento Generador", padding=10)
        gen_group.pack(fill='x', pady=5)
        
        ttk.Label(gen_group, text="Potencia Turbina (kW):").grid(row=0, column=0, pady=5)
        self.p_turbina = ttk.Entry(gen_group)
        self.p_turbina.insert(0, "5000")
        self.p_turbina.grid(row=0, column=1)
        
        ttk.Label(gen_group, text="RPM Turbina:").grid(row=1, column=0, pady=5)
        self.rpm = ttk.Entry(gen_group)
        self.rpm.insert(0, "600")
        self.rpm.grid(row=1, column=1)
        
        ttk.Button(gen_group, text="Calcular Generador", command=self.calc_generador, style='Success.TButton').grid(row=2, columnspan=2, pady=10)
        
        # --- Transformador ---
        trans_group = ttk.LabelFrame(col1, text="Selección Transformador", padding=10)
        trans_group.pack(fill='x', pady=5)
        
        ttk.Label(trans_group, text="Potencia Generación (kVA):").grid(row=0, column=0, pady=5)
        self.p_gen_kva = ttk.Entry(trans_group)
        self.p_gen_kva.grid(row=0, column=1)
        
        ttk.Button(trans_group, text="Seleccionar Transformador", command=self.calc_transformador, style='Success.TButton').grid(row=1, columnspan=2, pady=10)
        
        # --- Resultados ---
        ttk.Label(col2, text="Especificaciones Técnicas", font=('bold')).pack(pady=5)
        self.results = tk.Text(col2, height=20, width=40)
        self.results.pack(fill='both', expand=True)
        
        # Listar protecciones por defecto
        self.listar_protecciones()

    def calc_generador(self):
        try:
            pt = float(self.p_turbina.get())
            rpm = float(self.rpm.get())
            res = self.electro_calc.dimensionar_generador(pt, rpm)
            
            # Auto-fill transformer input
            self.p_gen_kva.delete(0, tk.END)
            self.p_gen_kva.insert(0, str(res['Potencia_Aparente_kVA']))
            
            # Guardar en datos compartidos
            self.datos.set_seccion('electro_generador', res)

            res_str = "--- GENERADOR SÍNCRONO ---\n"
            for k, v in res.items():
                res_str += f"{k}: {v}\n"
            
            self.log_result(res_str)
            
        except ValueError:
            messagebox.showerror("Error", "Datos inválidos")

    def calc_transformador(self):
        try:
            kva = float(self.p_gen_kva.get())
            res = self.electro_calc.seleccionar_transformador(kva)
            
            # Guardar en datos compartidos
            self.datos.set_seccion('electro_transformador', res)

            res_str = "\n--- TRANSFORMADOR DE POTENCIA ---\n"
            for k, v in res.items():
                res_str += f"{k}: {v}\n"
                
            self.log_result(res_str)
        except ValueError:
             messagebox.showerror("Error", "Datos inválidos")

    def listar_protecciones(self):
        prots = self.electro_calc.protecciones_electricas()
        txt = "\n--- PROTECCIONES ANSI RECOMENDADAS ---\n" + "\n".join(prots)
        self.results.insert(tk.END, txt)

    def log_result(self, text):
        self.results.insert(tk.END, text + "\n")
        self.results.see(tk.END)

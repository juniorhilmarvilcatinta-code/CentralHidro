import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
from core.turbina_selector import TurbinaSelector
from core.turbinas_reales import TurbinasReales
from core.datos_compartidos import DatosCompartidos
from gui.visualizador_3d import abrir_visualizador_3d

class TurbinaTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.selector = TurbinaSelector()
        self.turbinas_reales = TurbinasReales()
        self.datos = DatosCompartidos()
        self.turbina_seleccionada = None
        self.tipo_turbina_actual = None
        self.setup_ui()
        
        # Bindings para actualización automática
        self.salto_neto.bind('<KeyRelease>', self.auto_update)
        self.caudal.bind('<KeyRelease>', self.auto_update)
        self.rpm.bind('<KeyRelease>', self.auto_update)
        
        # Reload data when tab is visible
        self.frame.bind('<Visibility>', self.on_visibility)
        
        # Cargar datos si existen
        self.cargar_datos_compartidos()
    
    def on_visibility(self, event):
        """Recargar datos al cambiar de pestaña"""
        self.cargar_datos_compartidos()

    def setup_ui(self):
        # Panel izquierdo
        left_frame = ttk.LabelFrame(self.frame, text="Parámetros de Diseño", padding=10)
        left_frame.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
        
        ttk.Label(left_frame, text="Salto Neto (m):").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.salto_neto = ttk.Entry(left_frame, width=15)
        self.salto_neto.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(left_frame, text="Caudal (m³/s):").grid(row=1, column=0, sticky='e', padx=5, pady=5)
        self.caudal = ttk.Entry(left_frame, width=15)
        self.caudal.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(left_frame, text="RPM (opcional):").grid(row=2, column=0, sticky='e', padx=5, pady=5)
        self.rpm = ttk.Entry(left_frame, width=15)
        self.rpm.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Button(left_frame, text="Seleccionar Turbina", command=self.seleccionar_turbina, style='Success.TButton').grid(
            row=3, column=0, columnspan=2, pady=15
        )
        
        # Botón para visualizador 3D
        ttk.Button(left_frame, text="🎨 Ver Turbina en 3D", 
                  command=self.abrir_visualizador_3d_con_params,
                  style='Primary.TButton').grid(
            row=3, column=2, padx=5, pady=15
        )
        
        # Resultados de selección
        result_frame = ttk.LabelFrame(left_frame, text="Turbinas Recomendadas", padding=10)
        result_frame.grid(row=4, column=0, columnspan=2, sticky='nsew', pady=10)
        
        self.tree = ttk.Treeview(result_frame, columns=('Tipo', 'Puntuación', 'Eficiencia'), 
                                 show='headings', height=6)
        self.tree.heading('Tipo', text='Tipo')
        self.tree.heading('Puntuación', text='Idoneidad')
        self.tree.heading('Eficiencia', text='Eficiencia')
        
        self.tree.column('Tipo', width=100)
        self.tree.column('Puntuación', width=80)
        self.tree.column('Eficiencia', width=80)
        
        self.tree.pack(fill='both', expand=True)
        self.tree.bind('<<TreeviewSelect>>', self.on_turbina_select)
        
        # Panel derecho
        right_frame = ttk.LabelFrame(self.frame, text="Detalles de la Turbina", padding=10)
        right_frame.grid(row=0, column=1, sticky='nsew', padx=5, pady=5)
        
        # Información de la turbina
        self.info_text = tk.Text(right_frame, height=12, width=60, font=('Courier', 9))
        self.info_text.pack(fill='x', pady=(0, 10))
        
        # Gráficas
        self.fig = Figure(figsize=(10, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=right_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Configurar grid
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(0, weight=1)
    
    def cargar_datos_compartidos(self):
        """Carga datos desde el sistema compartido"""
        # Intentar cargar desde Hidráulica (Calculado) o Caudales (Diseño)
        
        # Solo cargar si los campos están vacíos para no sobrescribir ediciones del usuario en curso
        current_salto = self.salto_neto.get().strip()
        current_caudal = self.caudal.get().strip()

        # 1. Salto Neto (Prioridad: Hidráulica > 0.0)
        salto = self.datos.get('hidraulica', 'salto_neto')
        if not salto or salto == 0:
             # Si no hay salto neto calculado, buscar bruto o input directo
             salto = self.datos.get('hidraulica', 'salto_bruto')
             
        # 2. Caudal de Diseño
        q_diseno = self.datos.get('caudales', 'caudal_diseno')
        
        # Actualizar UI Si está vacío
        if (not current_salto) and salto and float(salto) > 0:
            self.salto_neto.delete(0, tk.END)
            self.salto_neto.insert(0, f"{float(salto):.2f}")
            
        if (not current_caudal) and q_diseno and float(q_diseno) > 0:
            self.caudal.delete(0, tk.END)
            self.caudal.insert(0, f"{float(q_diseno):.2f}")
    
    def seleccionar_turbina(self):
        try:
            salto = float(self.salto_neto.get())
            caudal = float(self.caudal.get())
            
            rpm_val = None
            if self.rpm.get().strip():
                rpm_val = float(self.rpm.get())
            
            # Seleccionar turbinas
            turbinas = self.selector.seleccionar_turbina(salto, caudal)
            
            if not turbinas:
                messagebox.showwarning("Advertencia", 
                    "No se encontraron turbinas adecuadas para estos parámetros")
                return
            
            # Limpiar y llenar tabla
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            for turb in turbinas:
                self.tree.insert('', 'end', values=(
                    turb['tipo'],
                    f"{turb['puntuacion']}/100",
                    f"{turb['eficiencia']*100:.0f}%"
                ))
            
            # Seleccionar la primera automáticamente
            if self.tree.get_children():
                self.tree.selection_set(self.tree.get_children()[0])
                self.on_turbina_select(None)
            
            # Actualizar datos compartidos (Sincronizar cambios manuales)
            # Esto permite al usuario modificar aquí y que se refleje en el reporte
            hidro_update = self.datos.get('hidraulica') or {}
            hidro_update['salto_neto'] = salto
            self.datos.set_seccion('hidraulica', hidro_update)

            caudal_update = self.datos.get('caudales') or {}
            caudal_update['caudal_diseno'] = caudal
            self.datos.set_seccion('caudales', caudal_update)
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def on_turbina_select(self, event):
        selection = self.tree.selection()
        if not selection:
            return
        
        item = self.tree.item(selection[0])
        tipo_turbina = item['values'][0]
        self.tipo_turbina_actual = tipo_turbina
        
        try:
            salto = float(self.salto_neto.get())
            caudal = float(self.caudal.get())
            
            # Obtener información de la turbina
            turbinas = self.selector.seleccionar_turbina(salto, caudal)
            turbina_info = next((t for t in turbinas if t['tipo'] == tipo_turbina), None)
            
            if turbina_info:
                self.mostrar_info_turbina(turbina_info, salto, caudal)
                self.graficar_turbina(tipo_turbina, caudal)
                
                # Guardar en datos compartidos
                self.datos.set_seccion('turbina', {
                    'tipo': tipo_turbina,
                    'eficiencia': turbina_info['eficiencia'],
                    'ns': turbina_info['ns'],
                    'numero_unidades': 1
                })
                
                # Calcular potencia para modelos reales
                potencia = 9.81 * caudal * salto * turbina_info['eficiencia']

                # Mostrar modelos reales disponibles
                self.mostrar_modelos_reales_disponibles(salto, caudal, potencia)
        
        except Exception as e:
            print(f"Error al mostrar info: {e}")
    
    def auto_update(self, event=None):
        """Actualiza automáticamente al cambiar inputs"""
        if self.salto_neto.get().strip() and self.caudal.get().strip():
            try:
                float(self.salto_neto.get())
                float(self.caudal.get())
                self.seleccionar_turbina()
            except ValueError:
                pass  # Ignorar si no es número válido
    
    def abrir_visualizador_3d_con_params(self):
        """Abre visualizador 3D con parámetros actuales"""
        if not self.tipo_turbina_actual:
            messagebox.showwarning("Advertencia", "Seleccione una turbina primero")
            return
        
        try:
            salto = float(self.salto_neto.get())
            caudal = float(self.caudal.get())
            
            # Llamar al visualizador actualizado (se modificará en visualizador_3d.py)
            from gui.visualizador_3d import abrir_visualizador_3d
            abrir_visualizador_3d(self.frame.winfo_toplevel(), self.tipo_turbina_actual, salto, caudal)
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos para salto y caudal")
        except Exception as e:
            messagebox.showerror("Error", f"Error al abrir visualizador 3D:\n{str(e)}")
    
    def mostrar_info_turbina(self, turbina, salto, caudal):
        self.info_text.delete(1.0, tk.END)
        
        # Calcular dimensiones
        dimensiones = self.selector.calcular_dimensiones_rodete(
            turbina['tipo'], salto, caudal
        )
        
        # Calcular potencia
        potencia = 9.81 * caudal * salto * turbina['eficiencia']
        
        info = f"""
╔══════════════════════════════════════════════════════════════════╗
║  TURBINA {turbina['tipo'].upper():^20}                              ║
╚══════════════════════════════════════════════════════════════════╝

Descripción: {turbina['descripcion']}

PARÁMETROS:
  Eficiencia:               {turbina['eficiencia']*100:.1f}%
  Velocidad Específica:     {turbina['ns']:.1f}
  Potencia Estimada:        {potencia:.2f} kW ({potencia/1000:.2f} MW)

DIMENSIONES DEL RODETE:
"""
        
        if 'diametro_rodete' in dimensiones:
            info += f"  Diámetro del Rodete:      {dimensiones['diametro_rodete']:.2f} m\n"
        
        if 'rpm' in dimensiones:
            info += f"  RPM:                      {dimensiones['rpm']:.0f}\n"
        
        if 'diametro_inyector' in dimensiones:
            info += f"  Diámetro Inyector:        {dimensiones['diametro_inyector']*1000:.1f} mm\n"
            info += f"  Número de Inyectores:     {dimensiones['numero_inyectores']}\n"
        
        if 'numero_alabes' in dimensiones:
            info += f"  Número de Álabes:         {dimensiones['numero_alabes']}\n"
        
        info += f"\nIDONEIDAD: {turbina['puntuacion']}/100\n"
        info += f"  ✓ Salto: {'Adecuado' if turbina['salto_ok'] else 'Fuera de rango'}\n"
        info += f"  ✓ Caudal: {'Adecuado' if turbina['caudal_ok'] else 'Fuera de rango'}\n"
        info += f"  ✓ Ns: {'Adecuado' if turbina['ns_ok'] else 'Fuera de rango'}\n"
        
        self.info_text.insert(1.0, info)
    
    def graficar_turbina(self, tipo_turbina, caudal_nominal):
        self.fig.clear()
        
        # Crear subplots
        ax1 = self.fig.add_subplot(1, 2, 1)
        ax2 = self.fig.add_subplot(1, 2, 2)
        
        # Gráfica 1: Curva de eficiencia
        caudales_pct, eficiencias = self.selector.calcular_curva_eficiencia(
            tipo_turbina, caudal_nominal
        )
        
        ax1.plot(caudales_pct, eficiencias * 100, 'b-', linewidth=2)
        ax1.fill_between(caudales_pct, eficiencias * 100, alpha=0.3)
        ax1.axvline(x=100, color='r', linestyle='--', label='Caudal nominal')
        ax1.set_title(f'Curva de Eficiencia - {tipo_turbina}', fontweight='bold')
        ax1.set_xlabel('Caudal (% del nominal)')
        ax1.set_ylabel('Eficiencia (%)')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        ax1.set_xlim(20, 120)
        
        # Gráfica 2: Comparación de turbinas
        tipos = list(self.selector.turbinas.keys())
        eficiencias_comp = [self.selector.turbinas[t]['eficiencia'] * 100 for t in tipos]
        colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6']
        
        bars = ax2.barh(tipos, eficiencias_comp, color=colors, alpha=0.7)
        
        # Resaltar la turbina seleccionada
        if tipo_turbina in tipos:
            idx = tipos.index(tipo_turbina)
            bars[idx].set_color('#e74c3c')
            bars[idx].set_alpha(1.0)
        
        ax2.set_title('Comparación de Eficiencias', fontweight='bold')
        ax2.set_xlabel('Eficiencia (%)')
        ax2.grid(True, alpha=0.3, axis='x')
        ax2.set_xlim(70, 95)
        
        self.fig.tight_layout()
        self.canvas.draw()

    
    def mostrar_modelos_reales_disponibles(self, salto, caudal, potencia):
        """Muestra modelos reales de turbinas disponibles"""
        try:
            # Buscar turbinas reales
            turbinas_reales = self.turbinas_reales.buscar_turbinas(potencia, salto, caudal)
            
            if turbinas_reales:
                # Agregar sección de modelos reales al texto de info
                texto_modelos = "\n\n" + "="*70 + "\n"
                texto_modelos += "MODELOS REALES DISPONIBLES:\n"
                texto_modelos += "="*70 + "\n\n"
                
                for i, turb in enumerate(turbinas_reales[:3], 1):  # Top 3
                    texto_modelos += f"{i}. {turb['modelo']} ({turb['fabricante']})\n"
                    texto_modelos += f"   Potencia: {turb['potencia_min']}-{turb['potencia_max']} kW\n"
                    texto_modelos += f"   Eficiencia: {turb['eficiencia_maxima']*100:.1f}%\n"
                    texto_modelos += f"   Costo estimado: ${turb['costo_estimado']:,.0f} USD\n"
                    texto_modelos += f"   Tiempo entrega: {turb['tiempo_entrega_meses']} meses\n"
                    texto_modelos += f"   Idoneidad: {turb['puntuacion']:.0f}/100\n\n"
                
                self.info_text.insert(tk.END, texto_modelos)
        except Exception as e:
            print(f"Error mostrando modelos reales: {e}")
    
    def ver_modelos_reales(self):
        """Abre ventana con modelos reales detallados"""
        try:
            salto = float(self.salto_neto.get())
            caudal = float(self.caudal.get())
            potencia = 9.81 * caudal * salto * 0.85  # Estimación
            
            # Buscar turbinas
            turbinas = self.turbinas_reales.buscar_turbinas(potencia, salto, caudal)
            
            if not turbinas:
                messagebox.showinfo("Info", "No se encontraron modelos compatibles")
                return
            
            # Crear ventana
            ventana = tk.Toplevel(self.frame)
            ventana.title("Modelos Reales de Turbinas")
            ventana.geometry("900x600")
            
            # Frame principal
            main_frame = ttk.Frame(ventana, padding=10)
            main_frame.pack(fill='both', expand=True)
            
            # Título
            ttk.Label(main_frame, text="MODELOS REALES DISPONIBLES", 
                     font=('Arial', 14, 'bold')).pack(pady=10)
            
            # Crear Treeview
            columns = ('Modelo', 'Fabricante', 'Potencia', 'Eficiencia', 'Costo', 'Entrega', 'Puntuación')
            tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=15)
            
            # Configurar columnas
            tree.heading('Modelo', text='Modelo')
            tree.heading('Fabricante', text='Fabricante')
            tree.heading('Potencia', text='Potencia (kW)')
            tree.heading('Eficiencia', text='Eficiencia')
            tree.heading('Costo', text='Costo (USD)')
            tree.heading('Entrega', text='Entrega (meses)')
            tree.heading('Puntuación', text='Idoneidad')
            
            tree.column('Modelo', width=150)
            tree.column('Fabricante', width=100)
            tree.column('Potencia', width=120)
            tree.column('Eficiencia', width=80)
            tree.column('Costo', width=120)
            tree.column('Entrega', width=100)
            tree.column('Puntuación', width=80)
            
            # Llenar datos
            for turb in turbinas:
                tree.insert('', 'end', values=(
                    turb['modelo'],
                    turb['fabricante'],
                    f"{turb['potencia_min']}-{turb['potencia_max']}",
                    f"{turb['eficiencia_maxima']*100:.1f}%",
                    f"${turb['costo_estimado']:,.0f}",
                    turb['tiempo_entrega_meses'],
                    f"{turb['puntuacion']:.0f}/100"
                ))
            
            tree.pack(fill='both', expand=True, pady=10)
            
            # Scrollbar
            scrollbar = ttk.Scrollbar(main_frame, orient='vertical', command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            scrollbar.pack(side='right', fill='y')
            
            # Frame de detalles
            detail_frame = ttk.LabelFrame(main_frame, text="Detalles", padding=10)
            detail_frame.pack(fill='x', pady=10)
            
            detail_text = tk.Text(detail_frame, height=8, font=('Courier', 9))
            detail_text.pack(fill='both', expand=True)
            
            def on_select(event):
                selection = tree.selection()
                if selection:
                    item = tree.item(selection[0])
                    modelo = item['values'][0]
                    
                    # Buscar detalles
                    turb_detalle = next((t for t in turbinas if t['modelo'] == modelo), None)
                    if turb_detalle:
                        detalles = f"""
Modelo: {turb_detalle['modelo']}
Fabricante: {turb_detalle['fabricante']}
Tipo: {turb_detalle['tipo']}

Rangos de Operación:
  Potencia: {turb_detalle['potencia_min']}-{turb_detalle['potencia_max']} kW
  Salto: {turb_detalle['salto_min']}-{turb_detalle['salto_max']} m
  Caudal: {turb_detalle['caudal_min']}-{turb_detalle['caudal_max']} m³/s

Características:
  Eficiencia Máxima: {turb_detalle['eficiencia_maxima']*100:.1f}%
  Precio Base: ${turb_detalle['precio_base_usd_kw']:.0f} USD/kW
  Costo Estimado: ${turb_detalle['costo_estimado']:,.0f} USD
  Tiempo de Entrega: {turb_detalle['tiempo_entrega_meses']} meses
  Garantía: {turb_detalle['garantia_años']} años
  Vida Útil: {turb_detalle['vida_util_años']} años

Idoneidad: {turb_detalle['puntuacion']:.0f}/100
                        """
                        detail_text.delete(1.0, tk.END)
                        detail_text.insert(1.0, detalles)
            
            tree.bind('<<TreeviewSelect>>', on_select)
            
            # Botones
            btn_frame = ttk.Frame(main_frame)
            btn_frame.pack(pady=10)
            
            ttk.Button(btn_frame, text="Comparar Fabricantes", 
                      command=lambda: self.comparar_fabricantes(potencia, salto, caudal)).pack(side='left', padx=5)
            ttk.Button(btn_frame, text="Cerrar", command=ventana.destroy).pack(side='left', padx=5)
            
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores válidos de salto y caudal")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def comparar_fabricantes(self, potencia, salto, caudal):
        """Compara ofertas de diferentes fabricantes"""
        try:
            comparacion = self.turbinas_reales.comparar_fabricantes(potencia, salto, caudal)
            
            if 'error' in comparacion:
                messagebox.showinfo("Info", comparacion['error'])
                return
            
            # Crear ventana de comparación
            ventana = tk.Toplevel(self.frame)
            ventana.title("Comparación de Fabricantes")
            ventana.geometry("800x500")
            
            main_frame = ttk.Frame(ventana, padding=10)
            main_frame.pack(fill='both', expand=True)
            
            ttk.Label(main_frame, text="COMPARACIÓN DE FABRICANTES", 
                     font=('Arial', 14, 'bold')).pack(pady=10)
            
            # Tabla comparativa
            columns = ('Fabricante', 'Modelo', 'Eficiencia', 'Costo', 'Entrega', 'Garantía', 'Puntuación')
            tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=10)
            
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=110)
            
            for comp in comparacion['comparacion']:
                tree.insert('', 'end', values=(
                    comp['fabricante'],
                    comp['modelo'],
                    f"{comp['eficiencia']*100:.1f}%",
                    f"${comp['costo']:,.0f}",
                    f"{comp['tiempo_entrega']} meses",
                    f"{comp['garantia']} años",
                    f"{comp['puntuacion']:.0f}/100"
                ))
            
            tree.pack(fill='both', expand=True, pady=10)
            
            # Recomendación
            if comparacion['recomendado']:
                rec = comparacion['recomendado']
                rec_text = f"""
RECOMENDADO: {rec['fabricante']} - {rec['modelo']}
Razón: Mejor puntuación de idoneidad ({rec['puntuacion']:.0f}/100)
                """
                ttk.Label(main_frame, text=rec_text, font=('Arial', 10, 'bold'), 
                         foreground='green').pack(pady=10)
            
            ttk.Button(main_frame, text="Cerrar", command=ventana.destroy).pack(pady=10)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")

    
    def abrir_visualizador_3d(self):
        """Abre el visualizador 3D de turbinas"""
        try:
            abrir_visualizador_3d(self.frame.winfo_toplevel())
        except Exception as e:
            messagebox.showerror("Error", f"Error al abrir visualizador 3D:\n{str(e)}")

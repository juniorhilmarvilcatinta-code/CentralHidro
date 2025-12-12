import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
from datetime import datetime
from core.datos_compartidos import DatosCompartidos
from core.exportador import ExportadorReportes
from core.analyzer.pdf_exporter import AnalyzerPDFExporter
import webbrowser
import os

class ResultadosTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.datos = DatosCompartidos()
        self.setup_ui()
    
    def setup_ui(self):
        # Panel superior - Resumen
        top_frame = ttk.LabelFrame(self.frame, text="Resumen del Proyecto", padding=10)
        top_frame.pack(fill='x', padx=5, pady=5)
        
        # Información del proyecto
        info_frame = ttk.Frame(top_frame)
        info_frame.pack(fill='x')
        
        ttk.Label(info_frame, text="Nombre del Proyecto:").grid(row=0, column=0, sticky='e', padx=5, pady=3)
        self.nombre_proyecto = ttk.Entry(info_frame, width=40)
        self.nombre_proyecto.grid(row=0, column=1, padx=5, pady=3)
        self.nombre_proyecto.insert(0, self.datos.get('proyecto', 'nombre') or "Central Hidroeléctrica")
        
        ttk.Label(info_frame, text="Ubicación:").grid(row=1, column=0, sticky='e', padx=5, pady=3)
        self.ubicacion = ttk.Entry(info_frame, width=40)
        self.ubicacion.grid(row=1, column=1, padx=5, pady=3)
        self.ubicacion.insert(0, self.datos.get('proyecto', 'ubicacion') or "")
        
        ttk.Label(info_frame, text="Fecha:").grid(row=2, column=0, sticky='e', padx=5, pady=3)
        fecha_actual = datetime.now().strftime("%d/%m/%Y")
        self.fecha = ttk.Entry(info_frame, width=40)
        self.fecha.grid(row=2, column=1, padx=5, pady=3)
        self.fecha.insert(0, fecha_actual)
        
        # Panel central - Resultados
        center_frame = ttk.LabelFrame(self.frame, text="Resultados Consolidados", padding=10)
        center_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Notebook para diferentes vistas
        self.results_notebook = ttk.Notebook(center_frame)
        self.results_notebook.pack(fill='both', expand=True)
        
        # Pestaña Resumen Técnico
        resumen_frame = ttk.Frame(self.results_notebook, padding=10)
        self.results_notebook.add(resumen_frame, text='Resumen Técnico')
        
        self.resumen_text = tk.Text(resumen_frame, font=('Courier', 10), wrap='word')
        resumen_scroll = ttk.Scrollbar(resumen_frame, command=self.resumen_text.yview)
        self.resumen_text.configure(yscrollcommand=resumen_scroll.set)
        
        self.resumen_text.pack(side='left', fill='both', expand=True)
        resumen_scroll.pack(side='right', fill='y')
        
        # Pestaña Gráficas
        graficas_frame = ttk.Frame(self.results_notebook, padding=10)
        self.results_notebook.add(graficas_frame, text='Gráficas')
        
        self.fig = Figure(figsize=(10, 8))
        self.canvas = FigureCanvasTkAgg(self.fig, master=graficas_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Pestaña Análisis Económico
        economico_frame = ttk.Frame(self.results_notebook, padding=10)
        self.results_notebook.add(economico_frame, text='Análisis Económico')
        self.setup_economico_tab(economico_frame)
        
        # Panel inferior - Botones
        bottom_frame = ttk.Frame(self.frame)
        bottom_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Button(bottom_frame, text="Generar Resumen", command=self.generar_resumen, style='Primary.TButton').pack(side='left', padx=5)
        ttk.Button(bottom_frame, text="Generar Gráficas", command=self.generar_graficas, style='Primary.TButton').pack(side='left', padx=5)
        ttk.Button(bottom_frame, text="📄 Exportar Reporte HTML", command=self.exportar_html, style='Success.TButton').pack(side='left', padx=5)
        ttk.Button(bottom_frame, text="📊 Exportar Excel", command=self.exportar_excel, style='Success.TButton').pack(side='left', padx=5)
        ttk.Button(bottom_frame, text="📕 Exportar Informe PDF (Integral)", command=self.exportar_pdf_integral, style='Success.TButton').pack(side='left', padx=5) # Highlighted as special/final
    
    def setup_economico_tab(self, parent):
        # Frame para inputs
        input_frame = ttk.LabelFrame(parent, text="Parámetros Económicos", padding=10)
        input_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(input_frame, text="Costo Inversión (USD):").grid(row=0, column=0, sticky='e', padx=5, pady=3)
        self.costo_inversion = ttk.Entry(input_frame, width=20)
        self.costo_inversion.grid(row=0, column=1, padx=5, pady=3)
        self.costo_inversion.insert(0, str(self.datos.get('economico', 'inversion_total') or "5000000"))
        
        ttk.Label(input_frame, text="Precio Energía (USD/kWh):").grid(row=1, column=0, sticky='e', padx=5, pady=3)
        self.precio_energia = ttk.Entry(input_frame, width=20)
        self.precio_energia.grid(row=1, column=1, padx=5, pady=3)
        self.precio_energia.insert(0, str(self.datos.get('economico', 'precio_energia') or "0.08"))
        
        ttk.Label(input_frame, text="Vida Útil (años):").grid(row=2, column=0, sticky='e', padx=5, pady=3)
        self.vida_util = ttk.Entry(input_frame, width=20)
        self.vida_util.grid(row=2, column=1, padx=5, pady=3)
        self.vida_util.insert(0, str(self.datos.get('economico', 'vida_util') or "50"))
        
        ttk.Label(input_frame, text="Tasa Descuento (%):").grid(row=3, column=0, sticky='e', padx=5, pady=3)
        self.tasa_descuento = ttk.Entry(input_frame, width=20)
        self.tasa_descuento.grid(row=3, column=1, padx=5, pady=3)
        self.tasa_descuento.insert(0, str(self.datos.get('economico', 'tasa_descuento')*100 if self.datos.get('economico', 'tasa_descuento') else "10"))
        
        ttk.Button(input_frame, text="Calcular", command=self.calcular_economico).grid(
            row=4, column=0, columnspan=2, pady=10
        )
        
        # Frame para resultados
        self.economico_text = tk.Text(parent, height=15, font=('Courier', 9))
        self.economico_text.pack(fill='both', expand=True, padx=5, pady=5)
    
    def generar_resumen(self):
        # Actualizar datos del proyecto
        self.datos.set_seccion('proyecto', {
            'nombre': self.nombre_proyecto.get(),
            'ubicacion': self.ubicacion.get(),
            'responsable': "Usuario"
        })
        
        # Obtener datos reales
        hidraulica = self.datos.get('hidraulica')
        turbina = self.datos.get('turbina')
        resultados = self.datos.get('resultados')
        caudales = self.datos.get('caudales')
        
        resumen = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    RESUMEN TÉCNICO DE LA CENTRAL HIDROELÉCTRICA              ║
╚══════════════════════════════════════════════════════════════════════════════╝

INFORMACIÓN GENERAL:
  Proyecto:                 {self.nombre_proyecto.get()}
  Ubicación:                {self.ubicacion.get()}
  Fecha:                    {self.fecha.get()}

═══════════════════════════════════════════════════════════════════════════════

PARÁMETROS HIDRÁULICOS:
  Salto Bruto:              {hidraulica.get('salto_bruto', 0):.2f} m
  Salto Neto:               {hidraulica.get('salto_neto', 0):.2f} m
  Pérdidas Totales:         {hidraulica.get('perdidas_totales', 0):.2f} m
  Caudal de Diseño:         {caudales.get('caudal_diseno', 0):.2f} m³/s
  Caudal Máximo:            {caudales.get('caudal_max', 0):.2f} m³/s
  Caudal Mínimo:            {caudales.get('caudal_min', 0):.2f} m³/s

POTENCIA:
  Potencia Hidráulica:      {hidraulica.get('potencia_hidraulica', 0):,.2f} kW
  Potencia en Turbina:      {hidraulica.get('potencia_turbina', 0):,.2f} kW
  Potencia Eléctrica:       {hidraulica.get('potencia_electrica', 0):,.2f} kW ({hidraulica.get('potencia_electrica', 0)/1000:.2f} MW)
  Eficiencia Global:        {hidraulica.get('eficiencia_turbina', 0)*hidraulica.get('eficiencia_generador', 0)*100:.1f}%

TURBINA SELECCIONADA:
  Tipo:                     {turbina.get('tipo', 'No seleccionada')}
  Eficiencia:               {turbina.get('eficiencia', 0)*100:.1f}%
  Velocidad Específica:     {turbina.get('ns', 0):.1f}
  RPM:                      {turbina.get('rpm', 0)}
  Número de Unidades:       {turbina.get('numero_unidades', 1)}

PRODUCCIÓN ANUAL ESTIMADA:
  Energía Anual:            {resultados.get('energia_anual', 0):,.2f} MWh/año
  Factor de Planta:         {resultados.get('factor_planta', 0):.1f}%
  Horas Equivalentes:       {resultados.get('horas_equivalentes', 0):,.0f} h/año
  CO₂ Evitado:              {resultados.get('co2_evitado', 0):,.2f} ton/año

═══════════════════════════════════════════════════════════════════════════════
Generado por: Sistema de Diseño de Centrales Hidroeléctricas
        """
        
        self.resumen_text.delete(1.0, tk.END)
        self.resumen_text.insert(1.0, resumen)
        
        messagebox.showinfo("Éxito", "Resumen técnico generado con datos actuales")
    
    def generar_graficas(self):
        self.fig.clear()
        
        # Obtener datos reales
        pot_elec = self.datos.get('hidraulica', 'potencia_electrica')
        pot_hid = self.datos.get('hidraulica', 'potencia_hidraulica')
        pot_turb = self.datos.get('hidraulica', 'potencia_turbina')
        
        # Crear subplots
        ax1 = self.fig.add_subplot(2, 2, 1)
        ax2 = self.fig.add_subplot(2, 2, 2)
        ax3 = self.fig.add_subplot(2, 2, 3)
        ax4 = self.fig.add_subplot(2, 2, 4)
        
        # Gráfica 1: Distribución de potencia
        if pot_hid > 0:
            perdidas_turb = pot_hid - pot_turb
            perdidas_gen = pot_turb - pot_elec
            perdidas_hid = self.datos.get('hidraulica', 'perdidas_totales') # Aproximación visual
            
            labels = ['Potencia\nEléctrica', 'Pérdidas\nGenerador', 'Pérdidas\nTurbina']
            sizes = [pot_elec, perdidas_gen, perdidas_turb]
            colors = ['#2ecc71', '#e67e22', '#e74c3c']
            explode = (0.1, 0, 0)
            
            ax1.pie(sizes, explode=explode, labels=labels, autopct='%1.1f%%',
                   colors=colors, startangle=90)
            ax1.set_title('Distribución de Potencia', fontweight='bold')
        else:
            ax1.text(0.5, 0.5, "Sin datos de potencia", ha='center')
        
        # Gráfica 2: Producción mensual (si hay datos de caudales)
        caudales = self.datos.get('caudales', 'mensuales')
        if caudales:
            meses = ['E', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D']
            # Estimación simple de producción proporcional al caudal (limitado por diseño)
            q_diseno = self.datos.get('caudales', 'caudal_diseno')
            salto = self.datos.get('hidraulica', 'salto_neto')
            ef = self.datos.get('turbina', 'eficiencia')
            
            produccion = []
            for q in caudales:
                q_eff = min(q, q_diseno)
                p = 9.81 * q_eff * salto * ef * 24 * 30 / 1000 # MWh aprox
                produccion.append(p)
            
            ax2.bar(meses, produccion, color='#3498db', alpha=0.7)
            ax2.set_title('Producción Mensual Estimada', fontweight='bold')
            ax2.set_ylabel('Energía (MWh)')
            ax2.grid(True, alpha=0.3, axis='y')
        else:
             ax2.text(0.5, 0.5, "Sin datos de caudales", ha='center')
        
        # Gráfica 3: Curva de eficiencia (genérica para el tipo seleccionado)
        tipo = self.datos.get('turbina', 'tipo')
        caudal_pct = np.linspace(30, 120, 50)
        
        if tipo == 'Pelton':
            eficiencia = 90 * (1 - 0.1 * ((caudal_pct - 100) / 100) ** 2) # Curva plana
        elif tipo == 'Kaplan':
            eficiencia = 92 * (1 - 0.15 * ((caudal_pct - 100) / 100) ** 2) # Curva muy plana
        else: # Francis
            eficiencia = 90 * (1 - 0.4 * ((caudal_pct - 100) / 100) ** 2) # Pico marcado
            
        ax3.plot(caudal_pct, eficiencia, 'b-', linewidth=2)
        ax3.fill_between(caudal_pct, eficiencia, alpha=0.3)
        ax3.axvline(x=100, color='r', linestyle='--', label='Punto nominal')
        ax3.set_title(f'Curva Eficiencia Típica ({tipo})', fontweight='bold')
        ax3.set_xlabel('Caudal (% nominal)')
        ax3.set_ylabel('Eficiencia (%)')
        ax3.grid(True, alpha=0.3)
        ax3.legend()
        
        # Gráfica 4: Indicadores Económicos
        van = self.datos.get('economico', 'van')
        inversion = self.datos.get('economico', 'inversion_total')
        
        if inversion > 0:
            componentes = ['Inversión', 'Ingresos (10a)', 'Costos O&M (10a)']
            ingresos_10 = self.datos.get('resultados', 'ingreso_anual') * 10
            costos_10 = self.datos.get('economico', 'costos_om') * 10
            
            valores = [inversion, ingresos_10, costos_10]
            colors_cost = ['#e74c3c', '#2ecc71', '#f39c12']
            
            ax4.barh(componentes, valores, color=colors_cost, alpha=0.7)
            ax4.set_title('Flujos Acumulados (10 años)', fontweight='bold')
            ax4.set_xlabel('Monto (USD)')
            ax4.grid(True, alpha=0.3, axis='x')
            
            # Formato miles/millones en eje X
            ax4.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e6:.1f}M'))
        else:
             ax4.text(0.5, 0.5, "Sin datos económicos", ha='center')
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def calcular_economico(self):
        try:
            inversion = float(self.costo_inversion.get())
            precio = float(self.precio_energia.get())
            vida = int(self.vida_util.get())
            tasa = float(self.tasa_descuento.get()) / 100
            
            # Guardar en datos compartidos
            self.datos.set_seccion('economico', {
                'inversion_total': inversion,
                'precio_energia': precio,
                'vida_util': vida,
                'tasa_descuento': tasa,
                'costos_om': inversion * 0.02 # Estimación inicial
            })
            
            # Calcular resultados automáticos (VAN, TIR, etc)
            # Esto debería hacerse en una clase de lógica, pero por simplicidad:
            energia_anual = self.datos.get('resultados', 'energia_anual')
            if energia_anual == 0:
                # Forzar cálculo si no existe
                self.datos.calcular_resultados_automaticos()
                energia_anual = self.datos.get('resultados', 'energia_anual')
            
            ingreso_anual = energia_anual * precio * 1000
            costo_om = inversion * 0.02
            flujo_neto = ingreso_anual - costo_om
            
            van = -inversion
            flujos = [-inversion]
            acumulado = -inversion
            payback = 0
            
            for año in range(1, vida + 1):
                f = flujo_neto / ((1 + tasa) ** año)
                # Flujo simple para payback
                acumulado += flujo_neto
                if payback == 0 and acumulado >= 0:
                     payback = año # Approx simple
                van += f
                flujos.append(flujo_neto)
            
            tir = (flujo_neto / inversion) * 100 # Simplificado
            if payback == 0 and flujo_neto > 0:
                 payback = inversion / flujo_neto
            
            # Actualizar datos compartidos con resultados económicos
            self.datos.set_seccion('economico', {
                'van': van,
                'tir': tir,
                'payback': payback,
                'costos_om': costo_om,
                'flujo_caja': flujos # Guardamos para el reporte
            })
            self.datos.set('resultados', 'ingreso_anual', ingreso_anual)
            
            resultado = f"""
╔══════════════════════════════════════════════════════════════════╗
║              ANÁLISIS ECONÓMICO DEL PROYECTO                     ║
╚══════════════════════════════════════════════════════════════════╝

INVERSIÓN:
  Inversión Inicial:        ${inversion:,.2f} USD
  Costo por kW Instalado:   ${inversion/(self.datos.get('hidraulica', 'potencia_electrica') or 1):.2f} USD/kW

INGRESOS:
  Energía Anual:            {energia_anual:,.0f} MWh/año
  Precio Energía:           ${precio:.4f} USD/kWh
  Ingreso Anual:            ${ingreso_anual:,.2f} USD/año

COSTOS OPERACIÓN:
  O&M Anual (2%):           ${costo_om:,.2f} USD/año
  Flujo Neto Anual:         ${flujo_neto:,.2f} USD/año

INDICADORES FINANCIEROS:
  VAN (Tasa {tasa*100:.0f}%):           ${van:,.2f} USD
  TIR Estimada:             {tir:.1f}%
  Periodo Retorno:          {payback:.1f} años
  Vida Útil:                {vida} años

CONCLUSIÓN:
  {'✓ Proyecto VIABLE económicamente' if van > 0 else '✗ Proyecto NO VIABLE'}
  {'✓ TIR superior a tasa de descuento' if tir > tasa*100 else '✗ TIR inferior a tasa de descuento'}
            """
            
            self.economico_text.delete(1.0, tk.END)
            self.economico_text.insert(1.0, resultado)
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
    
    def exportar_html(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".html",
            filetypes=[("HTML files", "*.html"), ("All files", "*.*")],
            initialfile=f"Reporte_{self.nombre_proyecto.get().replace(' ', '_')}.html"
        )
        if filename:
            exportador = ExportadorReportes(self.datos.get_all())
            exito, mensaje = exportador.exportar_html(filename)
            
            if exito:
                if messagebox.askyesno("Éxito", f"{mensaje}\n¿Desea abrir el reporte ahora?"):
                    webbrowser.open('file://' + os.path.realpath(filename))
            else:
                messagebox.showerror("Error", mensaje)
    
    def exportar_excel(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            initialfile=f"Datos_{self.nombre_proyecto.get().replace(' ', '_')}.xlsx"
        )
        if filename:
            try:
                exportador = ExportadorReportes(self.datos.get_all())
                exito, mensaje = exportador.exportar_excel(filename)
                
                if exito:
                    messagebox.showinfo("Éxito", f"Excel generado exitosamente:\n{filename}")
                else:
                    messagebox.showerror("Error", mensaje)
                    
            except ImportError:
                messagebox.showwarning("Advertencia", 
                    "Instalar openpyxl para exportar Excel:\n\npip install openpyxl")
            except Exception as e:
                messagebox.showerror("Error", f"Error al exportar: {str(e)}")

    def exportar_pdf_integral(self):
        # 1. Asegurar cálculos recientes antes de exportar
        if self.datos.get('economico', 'van') == 0:
            # Intentar correr cálculo económico rápido si faltan datos
            try:
                self.calcular_economico()
            except:
                pass

        # 2. Mapear 'DatosCompartidos' a la estructura que espera 'AnalyzerPDFExporter'
        # Estructura esperada:
        # { 'meta': {...}, 'energia': { 'tecnologia':..., 'resultados':...}, 'financiero': ..., 'ambiental': ... }
        
        datos = self.datos.get_all()
        
        # Preparar inputs resumen para la tabla
        inputs_resumen = {
            'caudal_diseno': datos['caudales']['caudal_diseno'],
            'salto_neto': datos['hidraulica']['salto_neto'],
            'eficiencia_turbina': datos['turbina']['eficiencia'],
            'inversion_total': datos['economico']['inversion_total'],
            'precio_energia': datos['economico']['precio_energia'],
            'tasa_descuento': datos['economico']['tasa_descuento'] * 100,
            'vida_util': datos['economico']['vida_util'],
            'costos_om': datos['economico']['costos_om'],
            
        }
        
        # Preparar estructura
        report_data = {
            "meta": {
                "proyecto": datos['proyecto']['nombre'] or "Proyecto Hidroeléctrico",
                "ubicacion": (lambda d: f"{d.get('direccion', 'Ubicación')} ({d.get('latitud',0):.4f}, {d.get('longitud',0):.4f})" if d.get('direccion') and d.get('direccion') != "Proyecto" else f"Lat: {d.get('latitud',0):.4f}, Lon: {d.get('longitud',0):.4f}")(datos.get('geo_ubicacion', {})),
                "fecha": datetime.now().isoformat(),
                "tipo_instalacion": datos['proyecto'].get('tipo', 'Central Hidroeléctrica'),
                "tecnologia": datos['proyecto'].get('tecnologia', 'Hidroeléctrica'),
                # Opcional: pasar imagen de mapa si existiera en share data o generarla
            },
            "energia": {
                "tecnologia": "hidro",
                "resultados": {
                     "potencia_instalada_kw": datos['hidraulica']['potencia_electrica'],
                     "energia_anual_mwh": datos['resultados']['energia_anual'],
                     "factor_planta": datos['resultados']['factor_planta']
                }
            },
            "financiero": {
                "npv": datos['economico']['van'],
                "irr": datos['economico']['tir'],
                "payback": datos['economico']['payback'],
                "roi": 0, # Se podría calcular
                "flujo_caja": datos['economico'].get('flujo_caja', [])
            },
            "ambiental": {
                "reduccion_tco2_anual": datos['resultados']['co2_evitado'],
                "autos_equivalentes": round(datos['resultados']['co2_evitado'] / 4.6, 1),
                "hectareas_bosque": round(datos['resultados']['co2_evitado'] / 0.7, 1)
            },
            "inputs_resumen": inputs_resumen,
            
            # SECCIONES DETALLADAS PARA REPORTE INTEGRAL
            "detalles": {
                "caudales": datos.get('caudales', {}),
                "hidraulica": datos.get('hidraulica', {}),
                "turbina": datos.get('turbina', {}),
                "civil": {
                    "geotecnia": datos.get('civil_geotecnia', {}),
                    "presa": datos.get('civil_presa', {}),
                    "tuberia": datos.get('civil_tuberia', {})
                },
                "electromecanica": {
                    "generador": datos.get('electro_generador', {}),
                    "transformador": datos.get('electro_transformador', {})
                },
                "gestion": {
                    "ambiental": datos.get('gestion_ambiental', {}),
                    "seguridad": datos.get('gestion_seguridad', {}),
                    "cronograma": datos.get('gestion_cronograma', {}),
                    "capex": datos.get('gestion_capex', {})
                }
            },
            "reporte_extras": datos.get('reporte_extras', {})
        }

        # Generar Gráficas y guardar imagen temporalmente
        try:
            self.generar_graficas() # Esto actualiza self.fig
            import tempfile
            fd, temp_graph_path = tempfile.mkstemp(suffix='.png')
            os.close(fd)
            self.fig.savefig(temp_graph_path, dpi=100)
            report_data['meta']['graph_image'] = temp_graph_path
        except Exception as e:
            print(f"No se pudo generar imagen de gráficas: {e}")
        
        # 3. Guardar
        filename = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF Documents", "*.pdf")],
            initialfile=f"Informe_Integral_{datos['proyecto']['nombre'].replace(' ','_')}.pdf"
        )
        
        if filename:
            try:
                exporter = AnalyzerPDFExporter(filename)
                exporter.generate_report(report_data)
                
                if messagebox.askyesno("Reporte Generado", f"Informe guardado en:\n{filename}\n\n¿Desea abrirlo?"):
                     try:
                        os.startfile(filename)
                     except:
                        pass
            except Exception as e:
                import traceback
                traceback.print_exc()
                messagebox.showerror("Error Exportación", f"Error generando PDF:\n{str(e)}")

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import tkintermapview
import requests
import threading
import os
import tempfile
from datetime import datetime
from core.datos_compartidos import DatosCompartidos

class UbicacionTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.datos = DatosCompartidos()
        
        # Estado actual
        self.current_lat = 0.0
        self.current_lon = 0.0
        self.current_address = ""
        self.current_location_name = "Proyecto"
        
        self.setup_ui()
        

    def setup_ui(self):
        # Configure layout (2 columns)
        self.frame.columnconfigure(0, weight=6) # Map
        self.frame.columnconfigure(1, weight=4) # Analyzer Panel
        self.frame.rowconfigure(0, weight=1)
        
        # --- LEFT PANEL: MAP ---
        map_frame = ttk.LabelFrame(self.frame, text="Mapa Mundial - Selección de Ubicación", padding=5)
        map_frame.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
        
        self.map_widget = tkintermapview.TkinterMapView(map_frame, corner_radius=0)
        self.map_widget.pack(fill='both', expand=True)
        self.map_widget.set_position(-9.19, -75.01) # Default Peru View
        self.map_widget.set_zoom(5)
        self.map_widget.add_left_click_map_command(self.on_map_click)
        
        # Search Overlay on Map
        search_overlay = tk.Frame(self.map_widget, bg="white")
        search_overlay.place(relx=0.02, rely=0.02, relwidth=0.4, height=40)
        
        self.search_entry = ttk.Entry(search_overlay)
        self.search_entry.pack(side='left', fill='both', expand=True, padx=2)
        self.search_entry.bind("<Return>", self.search_location)
        
        search_btn = ttk.Button(search_overlay, text="🔍", width=3, command=self.search_location)
        search_btn.pack(side='right', padx=2)

        # --- RIGHT PANEL: ANALYZER ---
        # Scrollable container for the analyzer inputs
        analyzer_container = ttk.Frame(self.frame)
        analyzer_container.grid(row=0, column=1, sticky='nsew', padx=5, pady=5)
        
        canvas = tk.Canvas(analyzer_container)
        scrollbar = ttk.Scrollbar(analyzer_container, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Header
        header = tk.Frame(scrollable_frame, bg='#2c3e50', height=50)
        header.pack(fill='x', pady=(0, 10))
        tk.Label(header, text="ANALIZADOR VIRTUAL DE ENERGÍA", fg='white', bg='#2c3e50', font=('Segoe UI', 12, 'bold')).pack(pady=10)
        
        # 1. Ubicación y Clima
        loc_frame = ttk.LabelFrame(scrollable_frame, text="1. Datos de Sitio (Automático)", padding=10)
        loc_frame.pack(fill='x', padx=5, pady=5)
        
        grid_loc = ttk.Frame(loc_frame)
        grid_loc.pack(fill='x')
        
        # Display Coords
        ttk.Label(grid_loc, text="Latitud:").grid(row=0, column=0, sticky='w')
        self.lat_entry = ttk.Entry(grid_loc, width=12)
        self.lat_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(grid_loc, text="Longitud:").grid(row=0, column=2, sticky='w')
        self.lon_entry = ttk.Entry(grid_loc, width=12)
        self.lon_entry.grid(row=0, column=3, padx=5)
        
        self.address_label = tk.Text(loc_frame, height=2, font=('Segoe UI', 8), bg='#f8f9fa')
        self.address_label.pack(fill='x', pady=5)
        
        # Climate Data Grid
        clim_frame = ttk.Frame(loc_frame)
        clim_frame.pack(fill='x', pady=5)
        
        self.climate_vars = {
            'Elevación (m)': tk.StringVar(value="-"),
            'Temperatura Media (°C)': tk.StringVar(value="-"),
            'Velocidad Viento (m/s)': tk.StringVar(value="-"),
            'Precipitación (mm)': tk.StringVar(value="-"),
            'Humedad Relativa (%)': tk.StringVar(value="-")
        }
        
        r=0
        for k, v in self.climate_vars.items():
            ttk.Label(clim_frame, text=k).grid(row=r, column=0, sticky='w')
            ttk.Entry(clim_frame, textvariable=v, width=10, state='readonly').grid(row=r, column=1, sticky='e', padx=10)
            r+=1
            
        ttk.Button(loc_frame, text="🔄 Actualizar Datos Satelitales", command=self.fetch_climate_data).pack(fill='x', pady=5)
        self.status_label = ttk.Label(loc_frame, text="", font=('Segoe UI', 8))
        self.status_label.pack()

        # 2. Configuración del Proyecto
        proj_frame = ttk.LabelFrame(scrollable_frame, text="2. Configuración del Proyecto", padding=10)
        proj_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(proj_frame, text="Tipo de Instalación:").grid(row=0, column=0, sticky='w')
        self.tipo_inst_cb = ttk.Combobox(proj_frame, values=["Central Hidroeléctrica", "Planta Solar", "Parque Eólico", "Industria", "Vivienda"], state="readonly")
        self.tipo_inst_cb.current(0)
        self.tipo_inst_cb.grid(row=0, column=1, sticky='ew', pady=2)
        
        ttk.Label(proj_frame, text="Tecnología a Evaluar:").grid(row=1, column=0, sticky='w')
        self.tech_cb = ttk.Combobox(proj_frame, values=["Hidroeléctrica", "Solar Fotovoltaica", "Eólica"], state="readonly")
        self.tech_cb.current(0)
        self.tech_cb.grid(row=1, column=1, sticky='ew', pady=2)
        
        self.tech_params_frame = ttk.Frame(proj_frame)
        self.tech_params_frame.grid(row=2, column=0, columnspan=2, pady=5, sticky='ew')
        
        # Dynamic params (default hydro)
        self.param_entries = {}
        self.update_tech_params()
        self.tech_cb.bind("<<ComboboxSelected>>", self.update_tech_params)

        # 3. Financiero
        fin_frame = ttk.LabelFrame(scrollable_frame, text="3. Datos Económicos", padding=10)
        fin_frame.pack(fill='x', padx=5, pady=5)
        
        self.fin_entries = {}
        fin_labels = [
            ("Inversión Est. ($):", "1000000"),
            ("Costos O&M ($/año):", "20000"),
            ("Precio Energía ($/MWh):", "60"),
            ("Tasa Descuento (%):", "10"),
            ("Vida Útil (años):", "25")
        ]
        
        for i, (lbl, default) in enumerate(fin_labels):
            ttk.Label(fin_frame, text=lbl).grid(row=i, column=0, sticky='w')
            e = ttk.Entry(fin_frame, width=15)
            e.insert(0, default)
            e.grid(row=i, column=1, sticky='e', pady=2)
            self.fin_entries[lbl] = e

        # Action Buttons
        btn_frame = ttk.Frame(scrollable_frame)
        btn_frame.pack(fill='x', padx=5, pady=10)
        
        ttk.Button(btn_frame, text="⚡ EJECUTAR ANÁLISIS", command=self.run_full_analysis).pack(fill='x', pady=2)
        ttk.Button(btn_frame, text="📄 Exportar Informe Ejecutivo (PDF)", command=self.export_report).pack(fill='x', pady=2)

        # Results Area
        res_frame = ttk.LabelFrame(scrollable_frame, text="Resultados del Análisis", padding=10)
        res_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        self.results_text = tk.Text(res_frame, height=15, font=('Consolas', 9), bg='#f4f4f4')
        self.results_text.pack(fill='both', expand=True)
        
        self.current_report = None

    def update_tech_params(self, event=None):
        # Clear previous
        for widget in self.tech_params_frame.winfo_children():
            widget.destroy()
        self.param_entries = {}
        
        tech = self.tech_cb.get()
        params = []
        
        if tech == "Hidroeléctrica":
            params = [("Caudal Diseño (m³/s)", "5.0"), ("Salto Neto (m)", "50.0"), ("Eficiencia (0-1)", "0.9")]
        elif tech == "Solar Fotovoltaica":
            params = [("Área Paneles (m²)", "100"), ("Eficiencia Panel (0-1)", "0.20"), ("Performance Ratio", "0.75")]
        elif tech == "Eólica":
            params = [("Num. Turbinas", "1"), ("Diámetro Rotor (m)", "40"), ("Eficiencia", "0.4")]
            
        for i, (lbl, default) in enumerate(params):
            ttk.Label(self.tech_params_frame, text=lbl).grid(row=i, column=0, sticky='w')
            e = ttk.Entry(self.tech_params_frame, width=10)
            e.insert(0, default)
            e.grid(row=i, column=1, sticky='e', padx=5, pady=2)
            self.param_entries[lbl] = e

    def run_full_analysis(self):
        from core.analyzer import VirtualAnalyzerEngine
        
        if not self.lat_entry.get():
            messagebox.showwarning("Faltan Datos", "Seleccione una ubicación primero")
            return

        try:
            # Gather Inputs
            inputs = {
                "nombre_proyecto": "Proyecto Virtual",
                "ubicacion": f"{self.lat_entry.get()}, {self.lon_entry.get()}",
                "tipo_instalacion": self.tipo_inst_cb.get(),
                
                # Financial
                "inversion": float(self.fin_entries["Inversión Est. ($):"].get()),
                "costos_om": float(self.fin_entries["Costos O&M ($/año):"].get()),
                "precio_energia": float(self.fin_entries["Precio Energía ($/MWh):"].get()),
                "tasa_descuento": float(self.fin_entries["Tasa Descuento (%):"].get()),
                "vida_util": int(self.fin_entries["Vida Útil (años):"].get())
            }
            
            # Tech specific
            tech = self.tech_cb.get()
            if tech == "Hidroeléctrica":
                inputs['tecnologia'] = 'hidro'
                inputs['caudal'] = float(self.param_entries["Caudal Diseño (m³/s)"].get())
                inputs['salto'] = float(self.param_entries["Salto Neto (m)"].get())
                inputs['eficiencia'] = float(self.param_entries["Eficiencia (0-1)"].get())
            elif tech == "Solar Fotovoltaica":
                inputs['tecnologia'] = 'solar'
                inputs['area'] = float(self.param_entries["Área Paneles (m²)"].get())
                inputs['irradiancia'] = 5.5 # Simplificación: Debería venir del clima, hardcoded por ahora para demo
                inputs['eficiencia_panel'] = float(self.param_entries["Eficiencia Panel (0-1)"].get())
            elif tech == "Eólica":
                inputs['tecnologia'] = 'eolica'
                inputs['num_turbinas'] = float(self.param_entries["Num. Turbinas"].get())
                inputs['diametro_rotor'] = float(self.param_entries["Diámetro Rotor (m)"].get())
                # Try to get wind from climate var, else default
                try: 
                    v_str = self.climate_vars['Velocidad Viento (m/s)'].get().split()[0]
                    inputs['viento'] = float(v_str)
                except:
                    inputs['viento'] = 6.0

            # RUN ENGINE
            engine = VirtualAnalyzerEngine()
            self.current_report = engine.run_analysis(inputs)
            
            # Display
            self.display_report(self.current_report)
            
        except ValueError as e:
            messagebox.showerror("Error de Entrada", "Por favor verifique que todos los campos numéricos sean válidos.")
        except Exception as e:
            messagebox.showerror("Error del Motor", f"Error al ejecutar análisis: {str(e)}")

    def display_report(self, report):
        self.results_text.delete(1.0, tk.END)
        
        # Summary String
        res = report['energia']['resultados']
        fin = report['financiero']
        env = report['ambiental']
        
        txt = f"""
==================================================
   INFORME EJECUTIVO DE VIABILIDAD - {report['meta']['fecha'][:10]}
==================================================

1. PRODUCCIÓN ENERGÉTICA ({report['energia']['tecnologia'].upper()})
   -----------------------------------------
   Potencia Instalada:     {res.get('potencia_instalada_kw', res.get('potencia_pico_kw', res.get('potencia_total_kw', 0)))} kW
   Energía Anual:          {res.get('energia_anual_mwh', 0)} MWh/año

2. ANÁLISIS FINANCIERO
   -----------------------------------------
   NPV (Valor Presente):   $ {fin['npv']:,.2f}
   Tasa Interna (IRR):     {fin['irr']}%
   Periodo Recupero:       {fin['payback']} años
   ROI:                    {fin['roi']}%

3. IMPACTO AMBIENTAL
   -----------------------------------------
   Reducción CO2:          {env['reduccion_tco2_anual']} tCO2/año
   Equiv. Autos:           {env['autos_equivalentes']} autos sacados
   Equiv. Bosque:          {env['hectareas_bosque']} has de bosque

==================================================
   RECOMENDACIÓN AUTOMÁTICA
==================================================
   { "✔️ PROYECTO VIABLE" if fin['npv'] > 0 else "❌ PROYECTO NO VIABLE (NPV Negativo)"}
"""
        self.results_text.insert(1.0, txt)

    def export_report(self):
        print("Botón Exportar presionado")
        if not self.current_report:
            print("No hay reporte actual")
            messagebox.showwarning("Exportar", "Primero debe ejecutar un análisis.")
            return
        
        print("Abriendo diálogo de guardado...")
        try:
            # Construct default filename
            safe_name = "".join([c for c in self.current_location_name if c.isalnum() or c in (' ', '-', '_')]).strip()
            date_str = datetime.now().strftime("%Y%m%d_%H%M")
            default_name = f"Reporte_{safe_name}_{date_str}.pdf"

            f = filedialog.asksaveasfilename(
                parent=self.frame,
                title="Guardar Informe Ejecutivo",
                initialfile=default_name,
                defaultextension=".pdf",
                filetypes=[("Documento PDF", "*.pdf"), ("Archivo JSON", "*.json")]
            )
            print(f"Archivo seleccionado: {f}")
            
            if f:
                try:
                    if f.endswith('.json'):
                        import json
                        with open(f, 'w') as file:
                            json.dump(self.current_report, file, indent=4)
                    else:
                        print("Iniciando exportación PDF...")
                        
                        # Fetch static map image if possible
                        map_img_path = self._download_static_map(self.current_lat, self.current_lon)
                        if map_img_path:
                            self.current_report['meta']['map_image'] = map_img_path

                        try:
                            from core.analyzer.pdf_exporter import AnalyzerPDFExporter
                        except ImportError as ie:
                            raise Exception(f"Falta la librería 'reportlab'. Error: {ie}")
                            
                        exporter = AnalyzerPDFExporter(f)
                        exporter.generate_report(self.current_report)
                        print("Reporte generado.")
                        
                        # Clean up temp map
                        if map_img_path and os.path.exists(map_img_path):
                            try:
                                os.remove(map_img_path)
                            except:
                                pass
                        
                    messagebox.showinfo("Exportar", f"Informe guardado exitosamente en:\n{f}")
                    
                    try:
                        os.startfile(f)
                    except:
                        pass
                        
                except Exception as e:
                    print(f"Error en generación: {e}")
                    import traceback
                    traceback.print_exc()
                    messagebox.showerror("Error Exportación", f"No se pudo generar el archivo:\n{str(e)}")
        except Exception as outer_e:
              print(f"Error al abrir diálogo: {outer_e}")
              messagebox.showerror("Error", f"Error inesperado: {outer_e}")

    def _download_static_map(self, lat, lon):
        try:
            # Try OpenStreetMap generic static map helper (Note: this is a public service, might be slow or rate limited)
            # or CartoDB via some static helper. 
            # We will use a reliable pattern: just download a tile or use a service.
            # Using 'staticmap' python lib would be best but assuming no deps, we try a public URL.
            # Mapbox requires key. 
            # Let's try to get a simple OSM static map from a free provider for demo purposes.
            # If it fails, we return None.
            
            url = f"https://staticmap.openstreetmap.de/staticmap.php?center={lat},{lon}&zoom=14&size=600x300&maptype=mapnik"
            resp = requests.get(url, headers={'User-Agent': 'CentralHidroApp/1.0'}, timeout=5)
            
            if resp.status_code == 200:
                # Save to temp file
                fd, path = tempfile.mkstemp(suffix='.png')
                with os.fdopen(fd, 'wb') as tmp:
                    tmp.write(resp.content)
                return path
        except Exception as e:
            print(f"Could not download static map: {e}")
        return None

    def search_location(self, event=None):
        address = self.search_entry.get()
        if not address:
            return
            
        self.status_label.config(text="Buscando...")
        self.frame.update()
        
        # Run search in a separate thread to prevent freezing
        threading.Thread(target=self._search_thread, args=(address,), daemon=True).start()

    def _search_thread(self, address):
        try:
            # PRUEBA PRIMARIA: Open-Meteo Geocoding (Más rápido y permisivo)
            def search_open_meteo(query):
                url = "https://geocoding-api.open-meteo.com/v1/search"
                params = {'name': query, 'count': 1, 'language': 'es', 'format': 'json'}
                try:
                    r = requests.get(url, params=params, timeout=10)
                    if r.status_code == 200:
                        data = r.json()
                        if 'results' in data and data['results']:
                            return {
                                'lat': data['results'][0]['latitude'],
                                'lon': data['results'][0]['longitude'],
                                'display_name': f"{data['results'][0]['name']}, {data['results'][0].get('country', '')}"
                            }
                except:
                    pass
                return None

            # PRUEBA SECUNDARIA: Nominatim (Respaldo)
            def search_nominatim(query):
                url = "https://nominatim.openstreetmap.org/search"
                headers = {'User-Agent': 'CentralHidroApp/5.0 (Edu)', 'Accept-Language': 'es'}
                params = {'q': query, 'format': 'json', 'limit': 1}
                try:
                    r = requests.get(url, params=params, headers=headers, timeout=15)
                    if r.status_code == 200:
                        data = r.json()
                        if data:
                            return {
                                'lat': float(data[0]['lat']),
                                'lon': float(data[0]['lon']),
                                'display_name': data[0]['display_name']
                            }
                except:
                    pass
                return None

            # 1. Intentar con Open-Meteo
            result = search_open_meteo(address)
            
            # 2. Si falla y no tiene país, intentar agregar ", Peru" para contexto
            if not result and "peru" not in address.lower():
                result = search_open_meteo(f"{address}, Peru")
                
            # 3. Si sigue fallando, intentar Nominatim
            if not result:
                result = search_nominatim(address)
            
            if result:
                # Update UI in main thread
                self.frame.after(0, lambda: self._update_map_after_search(
                    result['lat'], 
                    result['lon'], 
                    result['display_name']
                ))
            else:
                self.frame.after(0, lambda: messagebox.showwarning("Búsqueda", f"No se encontró: '{address}'\n\nIntente ser más específico (ej. 'Ciudad, Pais')"))
                self.frame.after(0, lambda: self.status_label.config(text="Ubicación no encontrada."))
                
        except Exception as e:
            print(f"Error búsqueda crítico: {e}")
            self.frame.after(0, lambda: self.status_label.config(text="Error de conexión."))

    def _update_map_after_search(self, lat, lon, display_name):
        self.map_widget.set_position(lat, lon)
        self.map_widget.set_zoom(12)
        self.status_label.config(text=f"Encontrado: {display_name[:40]}...")
        self.current_location_name = display_name.split(',')[0].strip() # Take just the first part (city/place)
        # Llama a on_map_click para actualizar marcadores y bajar datos
        self.on_map_click((lat, lon))

    def on_map_click(self, coords):
        self.current_lat, self.current_lon = coords
        
        # Update inputs
        self.lat_entry.delete(0, tk.END)
        self.lat_entry.insert(0, f"{self.current_lat:.6f}")
        
        self.lon_entry.delete(0, tk.END)
        self.lon_entry.insert(0, f"{self.current_lon:.6f}")
        
        # Marker
        self.map_widget.delete_all_marker()
        self.map_widget.set_marker(self.current_lat, self.current_lon, text="Ubicación Proyecto")
        
        # Address text (approx)
        self.address_label.delete(1.0, tk.END)
        self.address_label.insert(1.0, f"Lat: {self.current_lat:.4f}, Lon: {self.current_lon:.4f}")
        
        # Reset data visual indicator
        for var in self.climate_vars.values():
            var.set("Cargando...")
            
        self.status_label.config(text="Ubicación seleccionada. Obteniendo histórico anual (RETScreen)...")
        
        # Update shared data
        self.datos.set_seccion('geo_ubicacion', {
            'latitud': self.current_lat,
            'longitud': self.current_lon,
            'direccion': self.current_location_name # Guardar el nombre buscado/encontrado
        })
        
        # Fetch Data
        self.fetch_climate_data()

    def fetch_climate_data(self):
        if not self.current_lat or not self.current_lon:
            return
        threading.Thread(target=self._fetch_data_thread, daemon=True).start()
        
    def _fetch_data_thread(self):
        try:
            # Obtener datos HISTÓRICOS (Año completo anterior) para diseño real
            # Usamos el año 2023 como referencia completa más reciente
            url = "https://archive-api.open-meteo.com/v1/archive"
            params = {
                "latitude": self.current_lat,
                "longitude": self.current_lon,
                "start_date": "2023-01-01",
                "end_date": "2023-12-31",
                "daily": "temperature_2m_mean,precipitation_sum,windspeed_10m_max",
                "elevation": "nan", # Obtener elevación del modelo
                "timezone": "auto"
            }
            
            response = requests.get(url, params=params, timeout=15)
            if response.status_code != 200:
                raise Exception(f"API Error: {response.text}")
                
            data = response.json()
            
            # --- Procesamiento Estadístico (Tipo RETScreen) ---
            daily = data.get('daily', {})
            elevation = data.get('elevation', 0)
            
            # Temperatura Media Anual
            temps = daily.get('temperature_2m_mean', [])
            temps = [t for t in temps if t is not None]
            temp_avg = sum(temps) / len(temps) if temps else 0
            
            # Precipitación Total Anual
            precips = daily.get('precipitation_sum', [])
            precips = [p for p in precips if p is not None]
            precip_total = sum(precips)
            
            # Velocidad Viento Promedio
            winds = daily.get('windspeed_10m_max', [])
            winds = [w for w in winds if w is not None]
            wind_avg = sum(winds) / len(winds) if winds else 0
            
            self.frame.after(0, self._update_ui_data, temp_avg, precip_total, wind_avg, elevation)
            
        except Exception as e:
            print(e)
            self.frame.after(0, lambda: messagebox.showerror("Error", f"Fallo al obtener datos históricos: {str(e)}"))
            self.frame.after(0, lambda: self.status_label.config(text="Error de conexión"))

    def _update_ui_data(self, temp, precip, wind, elevation):
        self.climate_vars['Elevación (m)'].set(f"{elevation:.1f}")
        self.climate_vars['Temperatura Media (°C)'].set(f"{temp:.1f} (Media 2023)")
        self.climate_vars['Velocidad Viento (m/s)'].set(f"{wind:.1f} (Media 2023)")
        self.climate_vars['Precipitación (mm)'].set(f"{precip:.0f} (Total Anual)")
        self.climate_vars['Humedad Relativa (%)'].set("~") 
        
        self.status_label.config(text="Datos geo-climáticos históricos (2023) cargados.")
        
        # Save to shared data
        self.datos.set_seccion('clima', {
            'elevacion': elevation,
            'temperatura': temp,
            'velocidad_viento': wind,
            'precipitacion': precip
        })

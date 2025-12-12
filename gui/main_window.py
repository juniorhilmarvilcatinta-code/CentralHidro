import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from gui.tabs.dashboard_tab import DashboardTab
from gui.tabs.ubicacion_tab import UbicacionTab
from gui.tabs.caudal_tab import CaudalTab
from gui.tabs.hidraulica_tab import HidraulicaTab
from gui.tabs.turbina_tab import TurbinaTab
from gui.tabs.unidades_tab import UnidadesTab
from gui.tabs.optimizacion_tab import OptimizacionTab
from gui.tabs.produccion_tab import ProduccionTab
from gui.tabs.componentes_tab import ComponentesTab
from gui.tabs.resultados_tab import ResultadosTab
from gui.tabs.sensibilidad_tab import SensibilidadTab
from gui.tabs.ingenieria_civil_tab import IngenieriaCivilTab
from gui.tabs.electromecanica_tab import ElectromecanicaTab
from gui.tabs.gestion_tab import GestionTab
from core.proyecto_manager import ProyectoManager
from core.datos_compartidos import DatosCompartidos
import os

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.configure(bg='#f0f0f0')
        self.root.geometry("1280x800")
        
        # Configurar Icono de la Aplicación
        try:
            icon_path = os.path.join(os.getcwd(), 'logColor.ico')
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except Exception as e:
            print(f"No se pudo cargar el icono: {e}")

        self.proyecto_manager = ProyectoManager()
        self.datos_compartidos = DatosCompartidos()
        self.proyecto_actual_path = None
        
        # Estilos
        self.setup_styles()
        
        # Crear menú
        self.crear_menu()
        
        # Layout Principal
        # Contenedor principal que divide Sidebar y Contenido
        main_container = tk.Frame(root, bg='#f0f0f0')
        main_container.pack(fill='both', expand=True)
        
        # --- SIDEBAR (Izquierda) ---
        self.sidebar = tk.Frame(main_container, bg='#2c3e50', width=250)
        self.sidebar.pack(side='left', fill='y')
        self.sidebar.pack_propagate(False) # Mantener ancho fijo
        
        # Título en Sidebar con Logo
        title_frame = tk.Frame(self.sidebar, bg='#1a252f', height=160)
        title_frame.pack(fill='x')
        title_frame.pack_propagate(False)
        
        # Intentar cargar logo para el sidebar
        try:
            from PIL import Image, ImageTk
            logo_path = os.path.join(os.getcwd(), 'logColor.ico') # Usamos el de color para el sidebar oscuro
            if os.path.exists(logo_path):
                # Cargar y redimensionar
                pil_image = Image.open(logo_path)
                pil_image = pil_image.resize((48, 48), Image.Resampling.LANCZOS)
                self.logo_img = ImageTk.PhotoImage(pil_image)
                
                logo_label = tk.Label(title_frame, image=self.logo_img, bg='#1a252f')
                logo_label.pack(pady=(15, 5))
        except Exception as e:
            print(f"No se pudo cargar imagen del logo: {e}")
            # Fallback a texto grande si falla
            tk.Label(title_frame, text="⚡", font=('Segoe UI', 24), bg='#1a252f', fg='#3498db').pack(pady=(10, 0))
        
        tk.Label(
            title_frame,
            text="CentralHidro\nDesign System",
            font=('Segoe UI', 14, 'bold'),
            bg='#1a252f',
            fg='white',
            justify='center'
        ).pack(expand=True, pady=(0, 10))
        
        # --- ÁREA DE CONTENIDO (Derecha) ---
        self.content_area = tk.Frame(main_container, bg='#f0f0f0')
        self.content_area.pack(side='right', fill='both', expand=True)
        
        # Inicializar Pestañas (Tabs)
        # Pasamos content_area como padre, pero no las empaquetamos aún
        self.dashboard_tab = DashboardTab(self.content_area)
        self.ubicacion_tab = UbicacionTab(self.content_area)
        self.caudal_tab = CaudalTab(self.content_area)
        self.hidraulica_tab = HidraulicaTab(self.content_area)
        self.turbina_tab = TurbinaTab(self.content_area)
        self.unidades_tab = UnidadesTab(self.content_area)
        self.optimizacion_tab = OptimizacionTab(self.content_area)
        self.produccion_tab = ProduccionTab(self.content_area)
        self.componentes_tab = ComponentesTab(self.content_area)
        self.sensibilidad_tab = SensibilidadTab(self.content_area)
        self.resultados_tab = ResultadosTab(self.content_area)
        
        # Nuevas Pestañas de Ingeniería Integral
        self.ingenieria_civil_tab = IngenieriaCivilTab(self.content_area)
        self.electromecanica_tab = ElectromecanicaTab(self.content_area)
        self.gestion_tab = GestionTab(self.content_area)
        
        # Estructura de Navegación
        self.current_tab = None
        self.nav_buttons = {}
        
        self.crear_navegacion()
        
        # Barra de estado
        self.status_bar = tk.Label(
            self.content_area,
            text="Listo - Nuevo Proyecto",
            bd=1,
            relief='sunken',
            anchor='w',
            bg='#ecf0f1',
            font=('Segoe UI', 9)
        )
        self.status_bar.pack(side='bottom', fill='x')
        
        # Mostrar Dashboard por defecto
        self.mostrar_tab('Dashboard', self.dashboard_tab)
        
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Estilo para frames
        style.configure('Card.TFrame', background='white', relief='solid', borderwidth=1)
        
    def crear_navegacion(self):
        """Crea los botones de navegación agrupados en el Sidebar con Scroll"""
        
        # Crear contenedor para canvas y scrollbar
        sidebar_content = tk.Frame(self.sidebar, bg='#2c3e50')
        sidebar_content.pack(fill='both', expand=True)
        
        # Canvas
        canvas = tk.Canvas(sidebar_content, bg='#2c3e50', highlightthickness=0)
        scrollbar = ttk.Scrollbar(sidebar_content, orient="vertical", command=canvas.yview)
        
        # Frame interior (scrollable)
        nav_frame = tk.Frame(canvas, bg='#2c3e50')
        
        # Configurar scroll
        def configure_scroll(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
            
        nav_frame.bind("<Configure>", configure_scroll)
        
        # Ventana del canvas
        canvas_window = canvas.create_window((0, 0), window=nav_frame, anchor="nw", width=230) # Width ajustado para scrollbar
        
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar (Scrollbar a la derecha, canvas llena el resto)
        scrollbar.pack(side='right', fill='y')
        canvas.pack(side='left', fill='both', expand=True)
        
        # Bind MouseWheel (para scroll con rueda)
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        # Definición de Grupos y Módulos
        menu_structure = {
            "INICIO": [
                ("🏠 Dashboard", "Dashboard", self.dashboard_tab),
                ("🌍 Ubicación", "Ubicacion", self.ubicacion_tab)
            ],
            "DISEÑO": [
                ("📊 Caudales", "Caudal", self.caudal_tab),
                ("🏔️ Obra Civil", "IngenieriaCivil", self.ingenieria_civil_tab),
                ("💧 Hidráulica", "Hidraulica", self.hidraulica_tab),
                ("⚙️ Turbina", "Turbina", self.turbina_tab),
                ("⚡ Electromec.", "Electromecanica", self.electromecanica_tab),
                ("🏗️ Esquema", "Componentes", self.componentes_tab)
            ],
            "ANÁLISIS": [
                ("🔢 Unidades", "Unidades", self.unidades_tab),
                ("🔧 Optimización", "Optimizacion", self.optimizacion_tab),
                ("📅 Producción", "Produccion", self.produccion_tab),
                ("📉 Sensibilidad", "Sensibilidad", self.sensibilidad_tab)
            ],
            "RESULTADOS & GESTIÓN": [
                ("📋 Gestión", "Gestion", self.gestion_tab),
                ("📈 Reportes", "Resultados", self.resultados_tab)
            ]
        }
        
        # Colores por grupo para el proceso
        self.group_colors = {
            "INICIO": "#7f8c8d",      # Gris (Neutral)
            "DISEÑO": "#3498db",      # Azul (Acción)
            "ANÁLISIS": "#9b59b6",    # Morado (Cálculo)
            "RESULTADOS & GESTIÓN": "#27ae60"  # Verde (Finalización)
        }
        
        self.btn_group_map = {} # Guardar a qué grupo pertenece cada botón
        
        for group, items in menu_structure.items():
            # Etiqueta de Grupo con color distintivo
            group_color = self.group_colors.get(group, '#95a5a6')
            
            # Separador visual antes del grupo (excepto el primero)
            if group != "INICIO":
                tk.Frame(nav_frame, height=1, bg=group_color).pack(fill='x', padx=10, pady=(15, 5))
            
            tk.Label(
                nav_frame,
                text=group,
                bg='#2c3e50',
                fg=group_color,
                font=('Segoe UI', 9, 'bold', 'underline') if group != "INICIO" else ('Segoe UI', 9, 'bold'),
                anchor='w',
                padx=20
            ).pack(fill='x', pady=(5, 5))
            
            # Botones del Grupo
            for label, key, tab_instance in items:
                btn = tk.Button(
                    nav_frame,
                    text=f"  {label}", # Indentación visual
                    bg='#2c3e50',
                    fg='white',
                    font=('Segoe UI', 10),
                    anchor='w',
                    padx=15,
                    pady=8,
                    relief='flat',
                    activebackground=group_color,
                    activeforeground='white',
                    cursor='hand2',
                    command=lambda k=key, t=tab_instance: self.mostrar_tab(k, t)
                )
                btn.pack(fill='x', padx=5, pady=1) # Margen lateral para efecto "tarjeta"
                self.nav_buttons[key] = btn
                self.btn_group_map[key] = group_color
                
    def mostrar_tab(self, key, tab_instance):
        """Cambia la pestaña visible"""
        # Actualizar botones
        for k, btn in self.nav_buttons.items():
            if k == key:
                # Botón ACTIVO: Color del grupo y texto resaltado
                group_color = self.btn_group_map.get(k, '#3498db')
                btn.config(
                    bg=group_color, 
                    fg='white', 
                    font=('Segoe UI', 10, 'bold'),
                    relief='sunken'
                ) 
            else:
                # Botón INACTIVO: Color base
                btn.config(
                    bg='#2c3e50', 
                    fg='white', 
                    font=('Segoe UI', 10),
                    relief='flat'
                )
        
        # Ocultar pestaña actual
        if self.current_tab:
            self.current_tab.frame.pack_forget()
            
        # Mostrar nueva pestaña
        # Empaquetamos el frame de la pestaña en el área de contenido
        # fill='both', expand=True para que ocupe todo el espacio disponible (menos status bar)
        tab_instance.frame.pack(fill='both', expand=True, padx=20, pady=20)
        self.current_tab = tab_instance
    
    def crear_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Menú Archivo
        archivo_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=archivo_menu)
        archivo_menu.add_command(label="Nuevo Proyecto", command=self.nuevo_proyecto)
        archivo_menu.add_command(label="Abrir Proyecto...", command=self.abrir_proyecto)
        archivo_menu.add_command(label="Guardar Proyecto", command=self.guardar_proyecto)
        archivo_menu.add_command(label="Guardar Como...", command=self.guardar_proyecto_como)
        archivo_menu.add_separator()
        archivo_menu.add_command(label="Exportar Resumen (TXT)...", command=self.exportar_resumen)
        archivo_menu.add_command(label="Exportar Reporte PDF (Completo)...", command=self.exportar_pdf)
        archivo_menu.add_separator()
        archivo_menu.add_command(label="Salir", command=self.root.quit)
        
        # Menú Ayuda
        ayuda_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ayuda", menu=ayuda_menu)
        ayuda_menu.add_command(label="Manual de Usuario", command=self.mostrar_manual)
        ayuda_menu.add_command(label="Acerca de", command=self.mostrar_acerca_de)
    
    def nuevo_proyecto(self):
        # Diálogo para nuevo proyecto
        dialog = tk.Toplevel(self.root)
        dialog.title("Nuevo Proyecto")
        dialog.geometry("400x250")
        dialog.transient(self.root)
        dialog.grab_set()
        
        ttk.Label(dialog, text="Nombre del Proyecto:").grid(row=0, column=0, padx=10, pady=10, sticky='e')
        nombre_entry = ttk.Entry(dialog, width=30)
        nombre_entry.grid(row=0, column=1, padx=10, pady=10)
        
        ttk.Label(dialog, text="Ubicación:").grid(row=1, column=0, padx=10, pady=10, sticky='e')
        ubicacion_entry = ttk.Entry(dialog, width=30)
        ubicacion_entry.grid(row=1, column=1, padx=10, pady=10)
        
        ttk.Label(dialog, text="Responsable:").grid(row=2, column=0, padx=10, pady=10, sticky='e')
        responsable_entry = ttk.Entry(dialog, width=30)
        responsable_entry.grid(row=2, column=1, padx=10, pady=10)
        
        def crear():
            nombre = nombre_entry.get()
            if not nombre:
                messagebox.showwarning("Advertencia", "Ingrese un nombre para el proyecto")
                return
            
            self.proyecto_manager.nuevo_proyecto(
                nombre,
                ubicacion_entry.get(),
                responsable_entry.get()
            )
            
            # Reiniciar datos compartidos y sincronizar
            self.datos_compartidos.reset()
            self.datos_compartidos.set_seccion('proyecto', {
                'nombre': nombre,
                'ubicacion': ubicacion_entry.get(),
                'responsable': responsable_entry.get()
            })
            
            self.status_bar.config(text=f"Proyecto: {nombre}")
            self.nombre_proyecto.set(nombre)
            dialog.destroy()
            
            # Reset UI Tabs if needed
            self.mostrar_tab("Dashboard", self.dashboard_tab)
            messagebox.showinfo("Éxito", "Nuevo proyecto creado")
        
        ttk.Button(dialog, text="Crear", command=crear).grid(row=3, column=0, columnspan=2, pady=20)
    
    def abrir_proyecto(self):
        filepath = filedialog.askopenfilename(
            title="Abrir Proyecto",
            filetypes=[("Proyectos Hidroeléctricos", "*.json"), ("Todos los archivos", "*.*")]
        )
        
        if filepath:
            exito, mensaje = self.proyecto_manager.cargar_proyecto(filepath)
            if exito:
                self.proyecto_actual_path = filepath
                self.status_bar.config(text=f"Proyecto: {os.path.basename(filepath)}")
                
                # Cargar datos al sistema compartido
                proyecto = self.proyecto_manager.proyecto_actual
                
                # Cargar secciones estándar
                self.datos_compartidos.set_seccion('proyecto', proyecto['info_general'])
                self.datos_compartidos.set_seccion('caudales', proyecto['caudales'])
                self.datos_compartidos.set_seccion('hidraulica', proyecto['hidraulica'])
                self.datos_compartidos.set_seccion('turbina', proyecto['turbina'])
                self.datos_compartidos.set_seccion('economico', proyecto['economico'])
                self.datos_compartidos.set_seccion('resultados', proyecto['resultados'])
                
                # Cargar secciones nuevas (Integrales)
                if 'civil' in proyecto:
                    self.datos_compartidos.set_seccion('civil_geotecnia', proyecto['civil'].get('geotecnia', {}))
                    self.datos_compartidos.set_seccion('civil_presa', proyecto['civil'].get('presa', {}))
                    self.datos_compartidos.set_seccion('civil_tuberia', proyecto['civil'].get('tuberia', {}))
                
                if 'electromecanica' in proyecto:
                    self.datos_compartidos.set_seccion('electro_generador', proyecto['electromecanica'].get('generador', {}))
                    self.datos_compartidos.set_seccion('electro_transformador', proyecto['electromecanica'].get('transformador', {}))
                
                if 'gestion' in proyecto:
                    self.datos_compartidos.set_seccion('gestion_ambiental', proyecto['gestion'].get('ambiental', {}))
                    self.datos_compartidos.set_seccion('gestion_seguridad', proyecto['gestion'].get('seguridad', {}))
                    self.datos_compartidos.set_seccion('gestion_cronograma', proyecto['gestion'].get('cronograma', {}))
                    self.datos_compartidos.set_seccion('gestion_capex', proyecto['gestion'].get('capex', {}))
                
                self.nombre_proyecto.set(proyecto['info_general']['nombre'])
                messagebox.showinfo("Éxito", mensaje)
                
                # Refrescar tabs
                if hasattr(self.turbina_tab, 'cargar_datos_compartidos'):
                    self.turbina_tab.cargar_datos_compartidos()
            else:
                messagebox.showerror("Error", mensaje)
        else:
            self.guardar_proyecto_como()
    
    def guardar_proyecto(self):
        if self.proyecto_actual_path:
            # Recolectar datos actuales de SharedData antes de guardar
            datos = self.datos_compartidos.get_all()
            
            # Actualizar Gestor antes de guardar a disco
            self.proyecto_manager.actualizar_seccion('info_general', datos['proyecto'])
            self.proyecto_manager.actualizar_seccion('caudales', datos['caudales'])
            self.proyecto_manager.actualizar_seccion('hidraulica', datos['hidraulica'])
            self.proyecto_manager.actualizar_seccion('turbina', datos['turbina'])
            self.proyecto_manager.actualizar_seccion('economico', datos['economico'])
            self.proyecto_manager.actualizar_seccion('resultados', datos['resultados'])
            
            # Actualizar Nuevas Secciones
            self.proyecto_manager.actualizar_seccion('civil', {
                'geotecnia': datos.get('civil_geotecnia', {}),
                'presa': datos.get('civil_presa', {}),
                'tuberia': datos.get('civil_tuberia', {})
            })
            self.proyecto_manager.actualizar_seccion('electromecanica', {
                'generador': datos.get('electro_generador', {}),
                'transformador': datos.get('electro_transformador', {})
            })
            self.proyecto_manager.actualizar_seccion('gestion', {
                'ambiental': datos.get('gestion_ambiental', {}),
                'seguridad': datos.get('gestion_seguridad', {}),
                'cronograma': datos.get('gestion_cronograma', {}),
                'capex': datos.get('gestion_capex', {})
            })

            exito, mensaje = self.proyecto_manager.guardar_proyecto(self.proyecto_actual_path)
            if exito:
                self.status_bar.config(text=f"Proyecto guardado: {os.path.basename(self.proyecto_actual_path)}")
                messagebox.showinfo("Éxito", mensaje)
            else:
                messagebox.showerror("Error", mensaje)
        else:
            self.guardar_proyecto_como()
    
    def guardar_proyecto_como(self):
        filepath = filedialog.asksaveasfilename(
            title="Guardar Proyecto Como",
            filetypes=[("Proyectos Hidroeléctricos", "*.json"), ("Todos los archivos", "*.*")],
            defaultextension=".json"
        )
        
        if filepath:
            # Recolectar datos actuales de SharedData antes de guardar
            datos = self.datos_compartidos.get_all()
            
            # Actualizar Gestor antes de guardar a disco
            self.proyecto_manager.actualizar_seccion('info_general', datos['proyecto'])
            self.proyecto_manager.actualizar_seccion('caudales', datos['caudales'])
            self.proyecto_manager.actualizar_seccion('hidraulica', datos['hidraulica'])
            self.proyecto_manager.actualizar_seccion('turbina', datos['turbina'])
            self.proyecto_manager.actualizar_seccion('economico', datos['economico'])
            self.proyecto_manager.actualizar_seccion('resultados', datos['resultados'])
            
            # Actualizar Nuevas Secciones
            self.proyecto_manager.actualizar_seccion('civil', {
                'geotecnia': datos.get('civil_geotecnia', {}),
                'presa': datos.get('civil_presa', {}),
                'tuberia': datos.get('civil_tuberia', {})
            })
            self.proyecto_manager.actualizar_seccion('electromecanica', {
                'generador': datos.get('electro_generador', {}),
                'transformador': datos.get('electro_transformador', {})
            })
            self.proyecto_manager.actualizar_seccion('gestion', {
                'ambiental': datos.get('gestion_ambiental', {}),
                'seguridad': datos.get('gestion_seguridad', {}),
                'cronograma': datos.get('gestion_cronograma', {}),
                'capex': datos.get('gestion_capex', {})
            })
            
            exito, mensaje = self.proyecto_manager.guardar_proyecto(filepath)
            if exito:
                self.proyecto_actual_path = filepath
                self.status_bar.config(text=f"Proyecto: {os.path.basename(filepath)}")
                messagebox.showinfo("Éxito", mensaje)
            else:
                messagebox.showerror("Error", mensaje)
    
    def exportar_resumen(self):
        filepath = filedialog.asksaveasfilename(
            title="Exportar Resumen",
            filetypes=[("Archivo de Texto", "*.txt"), ("Todos los archivos", "*.*")],
            defaultextension=".txt"
        )
        
        if filepath:
            exito, mensaje = self.proyecto_manager.exportar_resumen(filepath)
            if exito:
                messagebox.showinfo("Éxito", mensaje)
            else:
                messagebox.showerror("Error", mensaje)

    def exportar_pdf(self):
        """Delega la exportación a la pestaña de resultados"""
        # Asegurarse de cargar la pestaña de resultados si no se ha hecho
        if hasattr(self.resultados_tab, 'exportar_pdf_integral'):
            self.resultados_tab.exportar_pdf_integral()
        else:
            messagebox.showerror("Error", "Módulo de reporte no disponible")
    
    def mostrar_manual(self):
        messagebox.showinfo("Manual", "Consulte el archivo MANUAL_USUARIO.md para instrucciones detalladas")
    
    def mostrar_acerca_de(self):
        messagebox.showinfo(
            "Acerca de",
            "Sistema de Diseño de Centrales Hidroeléctricas\n\n"
            "Versión 1.0\n"
            "Diciembre 2025\n\n"
            "Software profesional para el diseño y análisis\n"
            "de centrales hidroeléctricas.\n\n"
            "Similar a RETScreen para hidroelectricidad"
        )

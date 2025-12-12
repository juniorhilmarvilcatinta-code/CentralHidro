import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle
import numpy as np
from core.datos_compartidos import DatosCompartidos

class DashboardTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.datos = DatosCompartidos()
        self.setup_ui()
        
        # Registrar como observador
        self.datos.agregar_observador(self.on_datos_actualizados)
    
    def setup_ui(self):
        # Título
        title_frame = tk.Frame(self.frame, bg='#2c3e50', height=60)
        title_frame.pack(fill='x', padx=5, pady=5)
        title_frame.pack_propagate(False)
        
        tk.Label(
            title_frame,
            text="📊 DASHBOARD DEL PROYECTO",
            font=('Arial', 16, 'bold'),
            bg='#2c3e50',
            fg='white'
        ).pack(expand=True)
        
        # Contenedor principal
        main_container = ttk.Frame(self.frame)
        main_container.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Panel superior - KPIs
        kpi_frame = ttk.LabelFrame(main_container, text="Indicadores Clave", padding=10)
        kpi_frame.pack(fill='x', pady=(0, 10))
        
        self.crear_kpis(kpi_frame)
        
        # Panel medio - Gráficas y estado
        middle_frame = ttk.Frame(main_container)
        middle_frame.pack(fill='both', expand=True)
        
        # Izquierda - Estado del proyecto
        left_frame = ttk.LabelFrame(middle_frame, text="Estado del Proyecto", padding=10)
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 5))
        
        self.crear_estado_proyecto(left_frame)
        
        # Derecha - Gráficas resumen
        right_frame = ttk.LabelFrame(middle_frame, text="Resumen Visual", padding=10)
        right_frame.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        self.crear_graficas_resumen(right_frame)
        
        # Panel inferior - Alertas y recomendaciones
        alert_frame = ttk.LabelFrame(main_container, text="Alertas y Recomendaciones", padding=10)
        alert_frame.pack(fill='x', pady=(10, 0))
        
        self.alert_text = tk.Text(alert_frame, height=6, font=('Arial', 9), wrap='word')
        self.alert_text.pack(fill='both', expand=True)
        
        # Botón actualizar
        ttk.Button(
            main_container,
            text="🔄 Actualizar Dashboard",
            command=self.actualizar_dashboard
        ).pack(pady=10)
    
    def crear_kpis(self, parent):
        """Crea las tarjetas de KPIs"""
        kpis_container = ttk.Frame(parent)
        kpis_container.pack(fill='x')
        
        # Definir KPIs
        self.kpi_widgets = {}
        kpis = [
            ('potencia', 'Potencia Instalada', 'kW', '#3498db'),
            ('energia', 'Energía Anual', 'MWh/año', '#2ecc71'),
            ('van', 'VAN', 'USD', '#9b59b6'),
            ('tir', 'TIR', '%', '#e67e22'),
            ('co2', 'CO2 Evitado', 'ton/año', '#27ae60')
        ]
        
        for i, (key, label, unidad, color) in enumerate(kpis):
            kpi_frame = tk.Frame(kpis_container, bg=color, relief='raised', bd=2)
            kpi_frame.grid(row=0, column=i, padx=5, pady=5, sticky='ew')
            
            tk.Label(
                kpi_frame,
                text=label,
                font=('Arial', 9, 'bold'),
                bg=color,
                fg='white'
            ).pack(pady=(5, 0))
            
            valor_label = tk.Label(
                kpi_frame,
                text="0",
                font=('Arial', 18, 'bold'),
                bg=color,
                fg='white'
            )
            valor_label.pack()
            
            tk.Label(
                kpi_frame,
                text=unidad,
                font=('Arial', 8),
                bg=color,
                fg='white'
            ).pack(pady=(0, 5))
            
            self.kpi_widgets[key] = valor_label
            kpis_container.columnconfigure(i, weight=1)
    
    def crear_estado_proyecto(self, parent):
        """Crea el panel de estado del proyecto"""
        # Barra de progreso
        tk.Label(parent, text="Completitud del Proyecto:", font=('Arial', 10, 'bold')).pack(anchor='w', pady=(0, 5))
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(
            parent,
            variable=self.progress_var,
            maximum=100,
            length=300,
            mode='determinate'
        )
        self.progress_bar.pack(fill='x', pady=5)
        
        self.progress_label = tk.Label(parent, text="0%", font=('Arial', 12, 'bold'))
        self.progress_label.pack()
        
        # Checklist
        tk.Label(parent, text="\nEstado por Módulo:", font=('Arial', 10, 'bold')).pack(anchor='w', pady=(10, 5))
        
        checklist_frame = ttk.Frame(parent)
        checklist_frame.pack(fill='both', expand=True, pady=5)
        
        self.check_widgets = {}
        modulos = [
            ('caudales', '📊 Análisis de Caudales'),
            ('hidraulica', '💧 Cálculos Hidráulicos'),
            ('turbina', '⚙️ Selección de Turbina'),
            ('civil', '🏔️ Obra Civil'),
            ('electromecanica', '⚡ Electromecánica'),
            ('gestion', '📋 Gestión y Ambiente'),
            ('economico', '💰 Análisis Económico')
        ]
        
        for i, (key, label) in enumerate(modulos):
            frame = ttk.Frame(checklist_frame)
            frame.pack(fill='x', pady=2)
            
            check_label = tk.Label(frame, text="❌", font=('Arial', 12))
            check_label.pack(side='left', padx=5)
            
            tk.Label(frame, text=label, font=('Arial', 10)).pack(side='left')
            
            self.check_widgets[key] = check_label
        
        # Información del proyecto
        tk.Label(parent, text="\nInformación del Proyecto:", font=('Arial', 10, 'bold')).pack(anchor='w', pady=(10, 5))
        
        self.info_text = tk.Text(parent, height=6, font=('Courier', 9), wrap='word')
        self.info_text.pack(fill='both', expand=True)
    
    def crear_graficas_resumen(self, parent):
        """Crea las gráficas de resumen"""
        self.fig = Figure(figsize=(6, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=parent)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        self.actualizar_graficas()
    
    def actualizar_graficas(self):
        """Actualiza las gráficas del dashboard"""
        self.fig.clear()
        
        # Obtener datos
        potencia = self.datos.get('hidraulica', 'potencia_electrica')
        van = self.datos.get('economico', 'van')
        
        if potencia > 0:
            # Gráfica 1: Distribución de potencia
            ax1 = self.fig.add_subplot(2, 2, 1)
            
            pot_hid = self.datos.get('hidraulica', 'potencia_hidraulica')
            pot_turb = self.datos.get('hidraulica', 'potencia_turbina')
            pot_elec = self.datos.get('hidraulica', 'potencia_electrica')
            
            if pot_hid > 0:
                perdidas_turb = pot_hid - pot_turb
                perdidas_gen = pot_turb - pot_elec
                
                labels = ['Eléctrica', 'Pérd. Gen', 'Pérd. Turb']
                sizes = [pot_elec, perdidas_gen, perdidas_turb]
                colors = ['#2ecc71', '#e67e22', '#e74c3c']
                
                ax1.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
                ax1.set_title('Distribución de Potencia', fontsize=10, fontweight='bold')
            
            # Gráfica 2: Indicadores económicos
            ax2 = self.fig.add_subplot(2, 2, 2)
            
            if van != 0:
                tir = self.datos.get('economico', 'tir')
                payback = self.datos.get('economico', 'payback')
                
                indicadores = ['VAN\n(M USD)', 'TIR\n(%)', 'Payback\n(años)']
                valores = [van/1000000, tir, payback]
                colors_ind = ['#9b59b6', '#3498db', '#f39c12']
                
                bars = ax2.bar(indicadores, valores, color=colors_ind, alpha=0.7)
                ax2.set_title('Indicadores Económicos', fontsize=10, fontweight='bold')
                ax2.grid(True, alpha=0.3, axis='y')
                
                # Añadir valores
                for bar in bars:
                    height = bar.get_height()
                    ax2.text(bar.get_x() + bar.get_width()/2., height,
                            f'{height:.1f}',
                            ha='center', va='bottom', fontweight='bold')
            
            # Gráfica 3: Producción y emisiones
            ax3 = self.fig.add_subplot(2, 2, 3)
            
            energia = self.datos.get('resultados', 'energia_anual')
            co2 = self.datos.get('resultados', 'co2_evitado')
            
            if energia > 0:
                categorias = ['Energía\n(GWh/año)', 'CO2 Evitado\n(kton/año)']
                valores_prod = [energia/1000, co2/1000]
                colors_prod = ['#27ae60', '#16a085']
                
                bars = ax3.bar(categorias, valores_prod, color=colors_prod, alpha=0.7)
                ax3.set_title('Producción y Ambiente', fontsize=10, fontweight='bold')
                ax3.grid(True, alpha=0.3, axis='y')
                
                for bar in bars:
                    height = bar.get_height()
                    ax3.text(bar.get_x() + bar.get_width()/2., height,
                            f'{height:.1f}',
                            ha='center', va='bottom', fontweight='bold')
            
            # Gráfica 4: Estado del proyecto (gauge)
            ax4 = self.fig.add_subplot(2, 2, 4)
            
            porcentaje = self.datos.get('estado', 'porcentaje_completado')
            
            # Crear gauge
            theta = np.linspace(0, np.pi, 100)
            r = np.ones(100)
            
            # Fondo
            ax4.fill_between(theta, 0, r, color='#ecf0f1', alpha=0.3)
            
            # Progreso
            theta_prog = np.linspace(0, np.pi * (porcentaje/100), 100)
            if porcentaje < 50:
                color_prog = '#e74c3c'
            elif porcentaje < 80:
                color_prog = '#f39c12'
            else:
                color_prog = '#2ecc71'
            
            ax4.fill_between(theta_prog, 0, r, color=color_prog, alpha=0.7)
            
            # Texto
            ax4.text(np.pi/2, 0.5, f'{porcentaje:.0f}%',
                    ha='center', va='center', fontsize=20, fontweight='bold')
            ax4.text(np.pi/2, 0.2, 'Completado',
                    ha='center', va='center', fontsize=10)
            
            ax4.set_xlim(0, np.pi)
            ax4.set_ylim(0, 1.2)
            ax4.axis('off')
            ax4.set_title('Estado del Proyecto', fontsize=10, fontweight='bold')
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def actualizar_dashboard(self):
        """Actualiza todo el dashboard"""
        # Actualizar KPIs
        self.kpi_widgets['potencia'].config(
            text=f"{self.datos.get('hidraulica', 'potencia_electrica'):.0f}"
        )
        self.kpi_widgets['energia'].config(
            text=f"{self.datos.get('resultados', 'energia_anual'):.0f}"
        )
        self.kpi_widgets['van'].config(
            text=f"{self.datos.get('economico', 'van')/1000:.0f}k"
        )
        self.kpi_widgets['tir'].config(
            text=f"{self.datos.get('economico', 'tir'):.1f}"
        )
        self.kpi_widgets['co2'].config(
            text=f"{self.datos.get('resultados', 'co2_evitado'):.0f}"
        )
        
        # Actualizar barra de progreso
        porcentaje = self.datos.get('estado', 'porcentaje_completado')
        self.progress_var.set(porcentaje)
        self.progress_label.config(text=f"{porcentaje:.0f}%")
        
        # Actualizar checklist
        estado = self.datos.get('estado')
        self.check_widgets['caudales'].config(
            text="✅" if estado.get('caudales_completo') else "❌"
        )
        self.check_widgets['hidraulica'].config(
            text="✅" if estado.get('hidraulica_completo') else "❌"
        )
        self.check_widgets['turbina'].config(
            text="✅" if estado.get('turbina_completo') else "❌"
        )
        # Nuevos estados (asumiendo lógica básica de existencia de datos)
        self.check_widgets['civil'].config(
            text="✅" if self.datos.get('civil_presa') else "❌"
        )
        self.check_widgets['electromecanica'].config(
            text="✅" if self.datos.get('electro_generador') else "❌"
        )
        self.check_widgets['gestion'].config(
            text="✅" if self.datos.get('gestion_ambiental') else "❌"
        )
        self.check_widgets['economico'].config(
            text="✅" if estado.get('economico_completo') else "❌"
        )
        
        # Actualizar información del proyecto
        proyecto = self.datos.get('proyecto')
        turbina = self.datos.get('turbina')
        
        info = f"""
Proyecto: {proyecto.get('nombre', 'Sin nombre')}
Ubicación: {proyecto.get('ubicacion', 'No especificada')}
Responsable: {proyecto.get('responsable', 'No especificado')}

Turbina: {turbina.get('tipo', 'No seleccionada')}
Unidades: {turbina.get('numero_unidades', 0)}
        """
        
        self.info_text.delete(1.0, tk.END)
        self.info_text.insert(1.0, info.strip())
        
        # Actualizar alertas
        self.actualizar_alertas()
        
        # Actualizar gráficas
        self.actualizar_graficas()
    
    def actualizar_alertas(self):
        """Actualiza las alertas y recomendaciones"""
        self.alert_text.delete(1.0, tk.END)
        
        validacion = self.datos.validar_datos()
        
        alertas = []
        
        # Errores
        if validacion['errores']:
            alertas.append("🔴 ERRORES:")
            for error in validacion['errores']:
                alertas.append(f"   • {error}")
            alertas.append("")
        
        # Advertencias
        if validacion['advertencias']:
            alertas.append("⚠️ ADVERTENCIAS:")
            for adv in validacion['advertencias']:
                alertas.append(f"   • {adv}")
            alertas.append("")
        
        # Recomendaciones
        alertas.append("💡 RECOMENDACIONES:")
        
        porcentaje = self.datos.get('estado', 'porcentaje_completado')
        if porcentaje < 100:
            alertas.append("   • Complete todos los módulos para obtener resultados precisos")
        
        potencia = self.datos.get('hidraulica', 'potencia_electrica')
        if potencia > 0:
            if potencia < 100:
                alertas.append("   • Considere micro-central (<100 kW)")
            elif potencia < 1000:
                alertas.append("   • Mini-central (100-1000 kW) - Buen potencial")
            else:
                alertas.append("   • Pequeña central (>1 MW) - Excelente potencial")
        
        van = self.datos.get('economico', 'van')
        if van > 0:
            alertas.append("   • ✅ Proyecto económicamente viable")
        elif van < 0:
            alertas.append("   • ⚠️ VAN negativo - Revisar parámetros económicos")
        
        self.alert_text.insert(1.0, '\n'.join(alertas))
    
    def on_datos_actualizados(self, seccion, clave, valor):
        """Callback cuando los datos compartidos cambian"""
        # Actualizar dashboard automáticamente
        try:
            self.actualizar_dashboard()
        except:
            pass  # Evitar errores si el widget no está listo

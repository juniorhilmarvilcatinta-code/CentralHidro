"""
Temas y estilos visuales para el Sistema de Centrales Hidroeléctricas
Proporciona configuración de colores y estilos profesionales
"""

from tkinter import ttk

class TemasProfesionales:
    """Gestor de temas visuales profesionales"""
    
    # Paleta de colores profesional
    COLORES = {
        # Colores principales
        'primario': '#2c3e50',      # Azul oscuro
        'secundario': '#3498db',    # Azul claro
        'acento': '#e74c3c',        # Rojo
        'exito': '#2ecc71',         # Verde
        'advertencia': '#f39c12',   # Naranja
        'info': '#3498db',          # Azul
        'peligro': '#e74c3c',       # Rojo
        
        # Fondos
        'fondo': '#ecf0f1',         # Gris muy claro
        'fondo_oscuro': '#34495e',  # Gris oscuro
        'fondo_claro': '#ffffff',   # Blanco
        
        # Texto
        'texto': '#2c3e50',         # Oscuro
        'texto_claro': '#7f8c8d',   # Gris
        'texto_blanco': '#ffffff',  # Blanco
        
        # Bordes
        'borde': '#bdc3c7',         # Gris claro
        'borde_oscuro': '#95a5a6',  # Gris medio
        
        # Estados
        'hover': '#3498db',         # Azul al pasar mouse
        'activo': '#2980b9',        # Azul oscuro al hacer clic
        'deshabilitado': '#bdc3c7', # Gris claro
        
        # Gráficas
        'grafica_1': '#3498db',     # Azul
        'grafica_2': '#2ecc71',     # Verde
        'grafica_3': '#e74c3c',     # Rojo
        'grafica_4': '#f39c12',     # Naranja
        'grafica_5': '#9b59b6',     # Púrpura
        'grafica_6': '#1abc9c',     # Turquesa
    }
    
    # Fuentes
    FUENTES = {
        'titulo': ('Arial', 14, 'bold'),
        'subtitulo': ('Arial', 12, 'bold'),
        'normal': ('Arial', 10),
        'pequeña': ('Arial', 9),
        'codigo': ('Courier', 10),
        'grande': ('Arial', 16, 'bold'),
    }
    
    @classmethod
    def aplicar_tema_profesional(cls, root):
        """
        Aplica tema profesional a la aplicación
        
        Args:
            root: Ventana raíz de tkinter
        """
        style = ttk.Style(root)
        
        # Usar tema base
        try:
            style.theme_use('clam')
        except:
            style.theme_use('default')
        
        # ==================== CONFIGURACIÓN GENERAL ====================
        
        style.configure('.', 
            background=cls.COLORES['fondo'],
            foreground=cls.COLORES['texto'],
            font=cls.FUENTES['normal']
        )
        
        # ==================== FRAMES ====================
        
        style.configure('TFrame',
            background=cls.COLORES['fondo']
        )
        
        style.configure('Card.TFrame',
            background=cls.COLORES['fondo_claro'],
            relief='raised',
            borderwidth=1
        )
        
        # ==================== LABELS ====================
        
        style.configure('TLabel',
            background=cls.COLORES['fondo'],
            foreground=cls.COLORES['texto'],
            font=cls.FUENTES['normal']
        )
        
        style.configure('Title.TLabel',
            font=cls.FUENTES['titulo'],
            foreground=cls.COLORES['primario']
        )
        
        style.configure('Subtitle.TLabel',
            font=cls.FUENTES['subtitulo'],
            foreground=cls.COLORES['secundario']
        )
        
        style.configure('KPI.TLabel',
            font=cls.FUENTES['grande'],
            foreground=cls.COLORES['primario'],
            background=cls.COLORES['fondo_claro']
        )
        
        style.configure('Success.TLabel',
            foreground=cls.COLORES['exito'],
            font=cls.FUENTES['normal']
        )
        
        style.configure('Warning.TLabel',
            foreground=cls.COLORES['advertencia'],
            font=cls.FUENTES['normal']
        )
        
        style.configure('Error.TLabel',
            foreground=cls.COLORES['peligro'],
            font=cls.FUENTES['normal']
        )
        
        # ==================== BUTTONS ====================
        
        style.configure('TButton',
            font=cls.FUENTES['normal'],
            borderwidth=1,
            relief='raised',
            padding=(10, 5)
        )
        
        style.map('TButton',
            background=[
                ('active', cls.COLORES['hover']),
                ('pressed', cls.COLORES['activo']),
                ('disabled', cls.COLORES['deshabilitado'])
            ]
        )
        
        style.configure('Primary.TButton',
            background=cls.COLORES['primario'],
            foreground=cls.COLORES['texto_blanco'],
            font=cls.FUENTES['normal']
        )
        
        style.configure('Success.TButton',
            background=cls.COLORES['exito'],
            foreground=cls.COLORES['texto_blanco']
        )
        
        style.configure('Warning.TButton',
            background=cls.COLORES['advertencia'],
            foreground=cls.COLORES['texto_blanco']
        )
        
        style.configure('Danger.TButton',
            background=cls.COLORES['peligro'],
            foreground=cls.COLORES['texto_blanco']
        )
        
        # ==================== ENTRIES ====================
        
        style.configure('TEntry',
            fieldbackground=cls.COLORES['fondo_claro'],
            foreground=cls.COLORES['texto'],
            borderwidth=1,
            relief='solid'
        )
        
        # ==================== COMBOBOX ====================
        
        style.configure('TCombobox',
            fieldbackground=cls.COLORES['fondo_claro'],
            background=cls.COLORES['fondo_claro'],
            foreground=cls.COLORES['texto'],
            borderwidth=1
        )
        
        # ==================== NOTEBOOK (PESTAÑAS) ====================
        
        style.configure('TNotebook',
            background=cls.COLORES['fondo'],
            borderwidth=0
        )
        
        style.configure('TNotebook.Tab',
            background=cls.COLORES['fondo'],
            foreground=cls.COLORES['texto'],
            padding=(15, 8),
            font=cls.FUENTES['normal']
        )
        
        style.map('TNotebook.Tab',
            background=[
                ('selected', cls.COLORES['fondo_claro']),
                ('active', cls.COLORES['hover'])
            ],
            foreground=[
                ('selected', cls.COLORES['primario']),
                ('active', cls.COLORES['texto_blanco'])
            ]
        )
        
        # ==================== LABELFRAME ====================
        
        style.configure('TLabelframe',
            background=cls.COLORES['fondo'],
            foreground=cls.COLORES['primario'],
            borderwidth=2,
            relief='groove'
        )
        
        style.configure('TLabelframe.Label',
            background=cls.COLORES['fondo'],
            foreground=cls.COLORES['primario'],
            font=cls.FUENTES['subtitulo']
        )
        
        # ==================== PROGRESSBAR ====================
        
        style.configure('TProgressbar',
            background=cls.COLORES['exito'],
            troughcolor=cls.COLORES['fondo'],
            borderwidth=1,
            thickness=20
        )
        
        # ==================== SEPARATOR ====================
        
        style.configure('TSeparator',
            background=cls.COLORES['borde']
        )
        
        # ==================== SCROLLBAR ====================
        
        style.configure('TScrollbar',
            background=cls.COLORES['fondo'],
            troughcolor=cls.COLORES['fondo'],
            borderwidth=1,
            arrowcolor=cls.COLORES['texto']
        )
        
        # ==================== TREEVIEW ====================
        
        style.configure('Treeview',
            background=cls.COLORES['fondo_claro'],
            foreground=cls.COLORES['texto'],
            fieldbackground=cls.COLORES['fondo_claro'],
            borderwidth=1
        )
        
        style.configure('Treeview.Heading',
            background=cls.COLORES['primario'],
            foreground=cls.COLORES['texto_blanco'],
            font=cls.FUENTES['subtitulo']
        )
        
        style.map('Treeview',
            background=[('selected', cls.COLORES['secundario'])],
            foreground=[('selected', cls.COLORES['texto_blanco'])]
        )
    
    @classmethod
    def obtener_colores_grafica(cls, n=6):
        """
        Obtiene lista de colores para gráficas
        
        Args:
            n: Número de colores necesarios
            
        Returns:
            Lista de colores en formato hex
        """
        colores_base = [
            cls.COLORES['grafica_1'],
            cls.COLORES['grafica_2'],
            cls.COLORES['grafica_3'],
            cls.COLORES['grafica_4'],
            cls.COLORES['grafica_5'],
            cls.COLORES['grafica_6'],
        ]
        
        # Si se necesitan más colores, repetir la lista
        while len(colores_base) < n:
            colores_base.extend(colores_base)
        
        return colores_base[:n]
    
    @classmethod
    def obtener_color_estado(cls, valor, umbral_bueno, umbral_malo, invertir=False):
        """
        Obtiene color según el valor y umbrales
        
        Args:
            valor: Valor a evaluar
            umbral_bueno: Umbral para color verde
            umbral_malo: Umbral para color rojo
            invertir: Si True, invierte la lógica (menor es mejor)
            
        Returns:
            Color en formato hex
        """
        if not invertir:
            if valor >= umbral_bueno:
                return cls.COLORES['exito']
            elif valor >= umbral_malo:
                return cls.COLORES['advertencia']
            else:
                return cls.COLORES['peligro']
        else:
            if valor <= umbral_bueno:
                return cls.COLORES['exito']
            elif valor <= umbral_malo:
                return cls.COLORES['advertencia']
            else:
                return cls.COLORES['peligro']
    
    @classmethod
    def configurar_matplotlib(cls):
        """Configura matplotlib con colores profesionales"""
        try:
            import matplotlib.pyplot as plt
            
            # Configurar estilo
            plt.style.use('seaborn-v0_8-darkgrid')
            
            # Configurar colores por defecto
            plt.rcParams['axes.prop_cycle'] = plt.cycler(
                color=cls.obtener_colores_grafica(6)
            )
            
            # Configurar fuentes
            plt.rcParams['font.family'] = 'Arial'
            plt.rcParams['font.size'] = 10
            
            # Configurar ejes
            plt.rcParams['axes.facecolor'] = cls.COLORES['fondo_claro']
            plt.rcParams['axes.edgecolor'] = cls.COLORES['borde_oscuro']
            plt.rcParams['axes.labelcolor'] = cls.COLORES['texto']
            plt.rcParams['axes.titlesize'] = 12
            plt.rcParams['axes.titleweight'] = 'bold'
            
            # Configurar grid
            plt.rcParams['grid.color'] = cls.COLORES['borde']
            plt.rcParams['grid.alpha'] = 0.3
            
            # Configurar figura
            plt.rcParams['figure.facecolor'] = cls.COLORES['fondo_claro']
            plt.rcParams['figure.edgecolor'] = cls.COLORES['borde']
            
            # Configurar leyenda
            plt.rcParams['legend.facecolor'] = cls.COLORES['fondo_claro']
            plt.rcParams['legend.edgecolor'] = cls.COLORES['borde']
            
        except ImportError:
            pass  # matplotlib no disponible


# Función de conveniencia
def aplicar_tema(root):
    """
    Aplica tema profesional a la aplicación
    
    Args:
        root: Ventana raíz de tkinter
    """
    TemasProfesionales.aplicar_tema_profesional(root)
    TemasProfesionales.configurar_matplotlib()

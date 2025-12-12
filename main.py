"""
Sistema de Diseño de Centrales Hidroeléctricas v5.0
Aplicación profesional para cálculos y diseño de centrales hidroeléctricas
"""
import tkinter as tk
from tkinter import ttk, messagebox
from gui.main_window import MainWindow
from gui.ayuda_contextual import mostrar_ayuda_rapida
from gui.temas import aplicar_tema

def main():
    root = tk.Tk()
    root.title("⚡ Sistema de Centrales Hidroeléctricas v5.0 - Profesional")
    
    # PANTALLA COMPLETA AUTOMÁTICA
    root.state('zoomed')  # Windows: maximizar ventana
    # root.attributes('-zoomed', True)  # Linux: descomentar si usas Linux
    # root.attributes('-fullscreen', True)  # Mac: descomentar si usas Mac
    
    root.minsize(1200, 800)
    
    # Aplicar tema profesional
    aplicar_tema(root)
    
    app = MainWindow(root)
    
    # ==================== ATAJOS DE TECLADO ====================
    
    # Pantalla completa
    root.bind('<F11>', lambda e: root.attributes('-fullscreen', not root.attributes('-fullscreen')))
    root.bind('<Escape>', lambda e: root.attributes('-fullscreen', False))
    
    # Ayuda
    root.bind('<F1>', lambda e: mostrar_ayuda_rapida(root))
    
    # Guardar/Abrir proyecto (si existen los métodos)
    def safe_call(method_name):
        """Llama un método si existe"""
        if hasattr(app, method_name):
            getattr(app, method_name)()
    
    root.bind('<Control-s>', lambda e: safe_call('guardar_proyecto_rapido'))
    root.bind('<Control-o>', lambda e: safe_call('abrir_proyecto_rapido'))
    root.bind('<Control-n>', lambda e: safe_call('nuevo_proyecto_rapido'))
    root.bind('<Control-e>', lambda e: safe_call('exportar_rapido'))
    
    # Actualizar
    root.bind('<F5>', lambda e: safe_call('actualizar_dashboard'))
    
    # Salir
    def salir_aplicacion():
        if messagebox.askokcancel("Salir", "¿Desea salir de la aplicación?"):
            root.destroy()
    
    root.bind('<Control-q>', lambda e: salir_aplicacion())
    
    # ==================== MENSAJE DE BIENVENIDA ====================
    
    def mostrar_bienvenida():
        """Muestra mensaje de bienvenida al iniciar"""
        mensaje = """¡Bienvenido al Sistema de Centrales Hidroeléctricas v5.0!

Sistema profesional completo para diseño y análisis 
de centrales hidroeléctricas.

CARACTERÍSTICAS:
✓ 10 pestañas funcionales
✓ Optimización automática
✓ Producción mensual detallada
✓ Base de datos de turbinas reales
✓ Análisis de sensibilidad
✓ Exportación PDF/Excel

ATAJOS ÚTILES:
• F1: Ayuda rápida
• F5: Actualizar datos
• F11: Pantalla completa
• Ctrl+S: Guardar proyecto
• Ctrl+O: Abrir proyecto

¿Desea ver la ayuda rápida?"""
        
        respuesta = messagebox.askyesno(
            "Bienvenido - Sistema v5.0",
            mensaje,
            icon='info'
        )
        
        if respuesta:
            mostrar_ayuda_rapida(root)
    
    # Mostrar bienvenida después de 500ms
    root.after(500, mostrar_bienvenida)
    
    root.mainloop()

if __name__ == "__main__":
    main()

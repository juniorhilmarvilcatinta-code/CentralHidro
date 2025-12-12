"""
Sistema de Ayuda Contextual para el Sistema de Centrales Hidroeléctricas
Proporciona ventanas de ayuda detallada para cada pestaña
"""

import tkinter as tk
from tkinter import ttk

class AyudaContextual:
    """Ventana de ayuda contextual"""
    
    # Contenido de ayuda por pestaña
    AYUDA = {
        'dashboard': {
            'titulo': '🏠 Dashboard - Vista General',
            'contenido': """
DESCRIPCIÓN:
El Dashboard proporciona una vista general del estado del proyecto.

COMPONENTES:

1. KPIs Principales (5 tarjetas):
   • Potencia Total: Capacidad instalada en kW
   • Energía Anual: Producción estimada en MWh/año
   • Factor de Planta: Utilización de la capacidad (%)
   • VAN: Valor Actual Neto del proyecto (USD)
   • TIR: Tasa Interna de Retorno (%)

2. Gráficas de Resumen (4 gráficas):
   • Curva de Duración de Caudales
   • Distribución de Potencia
   • Flujo de Caja Acumulado
   • Análisis de Sensibilidad

3. Estado del Proyecto:
   • Progreso de completitud
   • Alertas y advertencias
   • Próximos pasos recomendados

CÓMO USAR:
1. Complete las otras pestañas primero
2. Vuelva al Dashboard para ver el resumen
3. Use los botones para navegar a secciones específicas
4. Exporte reportes desde aquí

INDICADORES DE ESTADO:
✅ Verde: Completado correctamente
⚠️ Amarillo: Requiere atención
❌ Rojo: Error o falta información
            """
        },
        
        'caudal': {
            'titulo': '📊 Curva de Caudales',
            'contenido': """
DESCRIPCIÓN:
Análisis hidrológico del río para determinar el caudal de diseño.

PASOS:

1. Ingresar Datos:
   • Caudal Máximo: Mayor caudal registrado
   • Caudal Mínimo: Menor caudal registrado
   • Caudal Medio: Promedio anual
   • Caudal Ecológico: Mínimo ambiental

2. Generar Curva:
   • Clic en "Generar Curva de Duración"
   • Se crea curva estadística de caudales
   • Muestra Q50, Q75, Q95

3. Seleccionar Caudal de Diseño:
   • Típicamente entre Q50 y Q95
   • Q50: Mayor energía, menor disponibilidad
   • Q95: Menor energía, mayor disponibilidad
   • Recomendado: Q75 para balance

INTERPRETACIÓN:
• Q50: Caudal superado 50% del tiempo
• Q75: Caudal superado 75% del tiempo
• Q95: Caudal superado 95% del tiempo

RECOMENDACIONES:
✓ Use datos de al menos 10 años
✓ Considere variación estacional
✓ Verifique caudal ecológico con autoridades
            """
        },
        
        'hidraulica': {
            'titulo': '💧 Cálculos Hidráulicos',
            'contenido': """
DESCRIPCIÓN:
Cálculos de saltos, pérdidas y potencias del sistema.

PARÁMETROS:

1. Salto Bruto:
   • Diferencia de elevación (m)
   • Medido entre toma y turbina
   • Usar levantamiento topográfico

2. Tubería de Presión:
   • Longitud: Distancia total (m)
   • Diámetro: Tamaño interno (m)
   • Rugosidad: Según material (mm)

3. Pérdidas Singulares:
   • Coeficiente K (típico: 2.0-5.0)
   • Incluye codos, válvulas, bifurcaciones

CÁLCULOS AUTOMÁTICOS:
✓ Velocidad en tubería
✓ Pérdidas por fricción (Darcy-Weisbach)
✓ Pérdidas singulares
✓ Salto neto disponible
✓ Potencia hidráulica
✓ Potencia eléctrica (con eficiencias)

VALIDACIÓN EN TIEMPO REAL:
• Velocidad óptima: 3-5 m/s
• Pérdidas aceptables: <10% del salto bruto
• Alertas automáticas si hay problemas

OPTIMIZACIÓN:
Use la pestaña "Optimización" para encontrar
el diámetro óptimo automáticamente.
            """
        },
        
        'turbina': {
            'titulo': '⚙️ Selección de Turbina',
            'contenido': """
DESCRIPCIÓN:
Selección del tipo y modelo de turbina más adecuado.

TIPOS DE TURBINAS:

1. PELTON (Impulso):
   • Salto: >200 m
   • Caudal: Bajo-medio
   • Eficiencia: 85-92%
   • Aplicación: Alta montaña

2. FRANCIS (Reacción):
   • Salto: 50-400 m
   • Caudal: Medio-alto
   • Eficiencia: 88-94%
   • Aplicación: Más versátil

3. KAPLAN (Reacción):
   • Salto: <50 m
   • Caudal: Alto
   • Eficiencia: 88-93%
   • Aplicación: Ríos de llanura

4. TURGO (Impulso):
   • Salto: 50-250 m
   • Caudal: Bajo-medio
   • Eficiencia: 80-87%
   • Aplicación: Pequeñas centrales

5. CROSSFLOW (Impulso):
   • Salto: 5-200 m
   • Caudal: Bajo
   • Eficiencia: 70-85%
   • Aplicación: Micro centrales

RECOMENDACIÓN AUTOMÁTICA:
El sistema recomienda el tipo óptimo según:
✓ Velocidad específica (Ns)
✓ Rango de operación
✓ Eficiencia esperada

BASE DE DATOS DE TURBINAS REALES:
• 13 modelos de 5 fabricantes
• Especificaciones técnicas completas
• Precios actualizados
• Curvas de eficiencia reales
            """
        },
        
        'unidades': {
            'titulo': '🔢 Múltiples Unidades',
            'contenido': """
DESCRIPCIÓN:
Análisis de configuraciones con múltiples turbinas.

VENTAJAS DE MÚLTIPLES UNIDADES:

1. Mayor Disponibilidad:
   • Si una falla, otras siguen operando
   • Mantenimiento sin parar toda la central

2. Mejor Eficiencia a Carga Parcial:
   • Operar unidades completas
   • Apagar unidades en caudales bajos

3. Flexibilidad Operativa:
   • Adaptación a variación de caudal
   • Optimización de producción

ANÁLISIS DISPONIBLE:

1. Comparación de Configuraciones:
   • 1, 2, 3, 4 unidades
   • Potencia por unidad
   • Costo total
   • Disponibilidad

2. Análisis de Disponibilidad:
   • Probabilidad de falla
   • Tiempo medio entre fallas (MTBF)
   • Disponibilidad del sistema

3. Análisis de Mantenimiento:
   • Horas de parada
   • Impacto en producción
   • Costos de mantenimiento

RECOMENDACIONES:
✓ 1 unidad: <1 MW, bajo presupuesto
✓ 2 unidades: 1-5 MW, balance costo/disponibilidad
✓ 3-4 unidades: >5 MW, alta confiabilidad
            """
        },
        
        'optimizacion': {
            'titulo': '🔧 Optimización Automática',
            'contenido': """
DESCRIPCIÓN:
Herramientas de optimización automática del diseño.

FUNCIONES DISPONIBLES:

1. OPTIMIZAR DIÁMETRO:
   • Encuentra diámetro que maximiza VAN
   • Considera pérdidas vs costo de tubería
   • Muestra gráficas de análisis
   • Resultado: Diámetro óptimo

2. OPTIMIZAR CONFIGURACIÓN COMPLETA:
   • Prueba 1, 2, 3, 4 unidades
   • Optimiza diámetro para cada caso
   • Considera economía de escala
   • Resultado: Mejor configuración

3. CALCULAR PRECIO MÍNIMO:
   • Precio mínimo para TIR objetivo
   • Considera inversión y O&M
   • Útil para negociaciones
   • Resultado: USD/kWh mínimo

4. OBTENER RECOMENDACIONES:
   • Analiza configuración actual
   • Identifica problemas
   • Sugiere mejoras específicas
   • Prioriza acciones

CÓMO USAR:
1. Complete datos en otras pestañas
2. Cargue datos del proyecto
3. Seleccione tipo de optimización
4. Revise resultados y gráficas
5. Aplique recomendaciones

INTERPRETACIÓN:
✓ VAN positivo: Proyecto viable
✓ Velocidad 3-5 m/s: Óptima
✓ Pérdidas <10%: Aceptables
            """
        },
        
        'produccion': {
            'titulo': '📅 Producción Mensual',
            'contenido': """
DESCRIPCIÓN:
Análisis detallado de producción mes a mes.

CARACTERÍSTICAS:

1. Cálculo Mensual:
   • Usa caudales mensuales reales
   • Eficiencia variable según carga
   • Considera mantenimiento
   • Descuenta caudal ecológico

2. Eficiencia a Carga Parcial:
   • Pelton: Amplio rango (70-100%)
   • Francis: Pico definido (60-100%)
   • Kaplan: Plana con álabes (75-100%)

3. Análisis de Estacionalidad:
   • Identifica temporadas
   • Coeficiente de variación
   • Relación máximo/mínimo
   • Caracterización del río

4. Cálculo de Ingresos:
   • Ingresos mensuales
   • Tarifas diferenciadas (opcional)
   • Ingreso anual total
   • Flujo de caja mensual

DATOS REQUERIDOS:
• Caudales mensuales (12 meses)
• Tipo de turbina
• Precio de energía
• Horas de mantenimiento

RESULTADOS:
✓ Energía mensual (MWh)
✓ Factor de planta mensual (%)
✓ Ingresos mensuales (USD)
✓ Análisis estacional completo

APLICACIONES:
• Planificación financiera
• Programación de mantenimiento
• Negociación de contratos
• Análisis de riesgo hidrológico
            """
        },
        
        'componentes': {
            'titulo': '🏗️ Componentes de la Central',
            'contenido': """
DESCRIPCIÓN:
Diseño y dimensionamiento de componentes civiles.

COMPONENTES PRINCIPALES:

1. PRESA Y TOMA:
   • Tipo de presa
   • Altura y longitud
   • Sistema de captación
   • Rejillas y compuertas

2. CANAL DE CONDUCCIÓN:
   • Longitud y sección
   • Revestimiento
   • Obras de arte
   • Tanque de carga

3. TUBERÍA DE PRESIÓN:
   • Material (acero, PEAD, FRP)
   • Diámetro y espesor
   • Bloques de anclaje
   • Válvulas y accesorios

4. CASA DE MÁQUINAS:
   • Dimensiones
   • Equipamiento
   • Sistema eléctrico
   • Puente grúa

5. CANAL DE DESCARGA:
   • Diseño hidráulico
   • Disipación de energía
   • Restitución al río

CÁLCULOS AUTOMÁTICOS:
✓ Volúmenes de excavación
✓ Cantidades de concreto
✓ Peso de tubería
✓ Área de construcción

ESQUEMA VISUAL:
• Diagrama del sistema completo
• Perfil longitudinal
• Componentes principales
• Cotas y dimensiones
            """
        },
        
        'sensibilidad': {
            'titulo': '📉 Análisis de Sensibilidad',
            'contenido': """
DESCRIPCIÓN:
Análisis de riesgo e incertidumbre del proyecto.

TIPOS DE ANÁLISIS:

1. ANÁLISIS UNIVARIADO:
   • Varía un parámetro a la vez
   • Rango: ±30% del valor base
   • Muestra impacto en VAN
   • Identifica variables críticas

2. DIAGRAMA TORNADO:
   • Compara sensibilidad de todas las variables
   • Ordena por impacto
   • Visualización clara
   • Prioriza gestión de riesgos

3. ANÁLISIS BIVARIADO:
   • Varía dos parámetros simultáneamente
   • Mapa de calor 2D
   • Identifica combinaciones críticas
   • Análisis de escenarios

4. SIMULACIÓN MONTE CARLO:
   • 1000+ simulaciones aleatorias
   • Distribuciones de probabilidad
   • VAN esperado y desviación
   • Probabilidad de VAN>0

5. ANÁLISIS DE ESCENARIOS:
   • Escenario optimista
   • Escenario base
   • Escenario pesimista
   • Comparación de resultados

VARIABLES ANALIZADAS:
• Precio de energía
• Costo de inversión
• Caudal disponible
• Tasa de descuento
• Costos O&M
• Factor de planta

INTERPRETACIÓN:
✓ Tornado: Variables más sensibles arriba
✓ Monte Carlo: Distribución de resultados
✓ Probabilidad >70%: Proyecto robusto
            """
        },
        
        'resultados': {
            'titulo': '📈 Resultados y Reportes',
            'contenido': """
DESCRIPCIÓN:
Resumen final y exportación de resultados.

SECCIONES:

1. RESUMEN TÉCNICO:
   • Parámetros hidráulicos
   • Configuración de turbinas
   • Producción de energía
   • Eficiencias del sistema

2. ANÁLISIS ECONÓMICO:
   • Inversión total
   • Costos de O&M
   • Ingresos proyectados
   • VAN, TIR, Payback

3. INDICADORES DE DESEMPEÑO:
   • Factor de planta
   • Disponibilidad
   • Eficiencia global
   • Costo nivelado (LCOE)

4. ANÁLISIS DE RIESGO:
   • Sensibilidad de variables
   • Escenarios
   • Probabilidad de éxito

EXPORTACIÓN:

1. REPORTE PDF:
   • Documento profesional completo
   • Gráficas y tablas
   • Listo para presentación
   • Formato estándar

2. REPORTE EXCEL:
   • Datos en hojas de cálculo
   • Tablas editables
   • Gráficas dinámicas
   • Análisis adicional

3. DATOS JSON:
   • Formato estructurado
   • Intercambio de datos
   • Integración con otros sistemas

CÓMO USAR:
1. Complete todas las pestañas
2. Revise el resumen
3. Seleccione formato de exportación
4. Guarde el reporte
5. Use para presentaciones o estudios

APLICACIONES:
✓ Estudios de prefactibilidad
✓ Diseño preliminar
✓ Presentaciones a inversionistas
✓ Solicitud de financiamiento
✓ Documentación técnica
            """
        }
    }
    
    @staticmethod
    def mostrar_ayuda(pestaña, parent=None):
        """
        Muestra ventana de ayuda para una pestaña específica
        
        Args:
            pestaña: Nombre de la pestaña
            parent: Ventana padre (opcional)
        """
        if pestaña not in AyudaContextual.AYUDA:
            return
        
        ayuda = AyudaContextual.AYUDA[pestaña]
        
        # Crear ventana
        ventana = tk.Toplevel(parent)
        ventana.title(f"Ayuda - {ayuda['titulo']}")
        ventana.geometry("700x600")
        
        # Frame principal
        main_frame = ttk.Frame(ventana, padding=10)
        main_frame.pack(fill='both', expand=True)
        
        # Título
        titulo_label = ttk.Label(
            main_frame,
            text=ayuda['titulo'],
            font=('Arial', 14, 'bold')
        )
        titulo_label.pack(pady=(0, 10))
        
        # Separador
        ttk.Separator(main_frame, orient='horizontal').pack(fill='x', pady=5)
        
        # Frame con scrollbar para contenido
        text_frame = ttk.Frame(main_frame)
        text_frame.pack(fill='both', expand=True)
        
        scrollbar = ttk.Scrollbar(text_frame)
        scrollbar.pack(side='right', fill='y')
        
        text_widget = tk.Text(
            text_frame,
            wrap='word',
            font=('Courier', 10),
            yscrollcommand=scrollbar.set,
            padx=10,
            pady=10
        )
        text_widget.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=text_widget.yview)
        
        # Insertar contenido
        text_widget.insert('1.0', ayuda['contenido'])
        text_widget.config(state='disabled')
        
        # Botón cerrar
        ttk.Button(
            main_frame,
            text="Cerrar",
            command=ventana.destroy
        ).pack(pady=(10, 0))
        
        # Centrar ventana
        ventana.transient(parent)
        ventana.grab_set()
        
        # Atajo de teclado para cerrar
        ventana.bind('<Escape>', lambda e: ventana.destroy())


def mostrar_ayuda_rapida(parent=None):
    """Muestra ventana de ayuda rápida general"""
    ventana = tk.Toplevel(parent)
    ventana.title("Ayuda Rápida - Sistema de Centrales Hidroeléctricas")
    ventana.geometry("600x500")
    
    main_frame = ttk.Frame(ventana, padding=15)
    main_frame.pack(fill='both', expand=True)
    
    titulo = ttk.Label(
        main_frame,
        text="⚡ Ayuda Rápida",
        font=('Arial', 16, 'bold')
    )
    titulo.pack(pady=(0, 10))
    
    contenido = """
ATAJOS DE TECLADO:

F1          - Ayuda contextual de la pestaña actual
F5          - Actualizar datos
F11         - Pantalla completa
Escape      - Salir de pantalla completa
Ctrl+S      - Guardar proyecto
Ctrl+O      - Abrir proyecto
Ctrl+N      - Nuevo proyecto
Ctrl+E      - Exportar resultados
Ctrl+Q      - Salir

FLUJO DE TRABAJO RECOMENDADO:

1. Dashboard → Ver estado inicial
2. Caudales → Ingresar datos hidrológicos
3. Hidráulica → Calcular saltos y potencias
4. Turbina → Seleccionar tipo y modelo
5. Múltiples Unidades → Comparar configuraciones
6. Optimización → Optimizar diseño
7. Producción Mensual → Analizar producción
8. Componentes → Diseñar obras civiles
9. Sensibilidad → Analizar riesgos
10. Resultados → Exportar reportes

CONSEJOS:

✓ Guarde su proyecto frecuentemente
✓ Use tooltips (pase el mouse sobre campos)
✓ Presione F1 para ayuda contextual
✓ Revise el Dashboard regularmente
✓ Exporte reportes en PDF para presentaciones

SOPORTE:

Para más información, consulte:
• MANUAL_USUARIO.md
• GUIA_NUEVAS_FUNCIONES.txt
• FORMULAS_TECNICAS.md
    """
    
    text_frame = ttk.Frame(main_frame)
    text_frame.pack(fill='both', expand=True)
    
    scrollbar = ttk.Scrollbar(text_frame)
    scrollbar.pack(side='right', fill='y')
    
    text_widget = tk.Text(
        text_frame,
        wrap='word',
        font=('Courier', 10),
        yscrollcommand=scrollbar.set,
        padx=10,
        pady=10
    )
    text_widget.pack(side='left', fill='both', expand=True)
    scrollbar.config(command=text_widget.yview)
    
    text_widget.insert('1.0', contenido)
    text_widget.config(state='disabled')
    
    ttk.Button(
        main_frame,
        text="Cerrar",
        command=ventana.destroy
    ).pack(pady=(10, 0))
    
    ventana.transient(parent)
    ventana.bind('<Escape>', lambda e: ventana.destroy())

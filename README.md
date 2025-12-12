# Sistema de Diseño de Centrales Hidroeléctricas

Aplicación de escritorio para el diseño, cálculo y análisis de centrales hidroeléctricas.

## Características

### 📊 Análisis de Caudales
- Curva de duración de caudales
- Cálculo de caudal de diseño
- Estadísticas hidrológicas
- Visualización gráfica

### 💧 Cálculos Hidráulicos
- Salto bruto y neto
- Pérdidas por fricción (Darcy-Weisbach)
- Pérdidas singulares
- Cálculo de potencia hidráulica
- Dimensionamiento de tuberías
- Análisis de golpe de ariete

### ⚙️ Selección de Turbinas
- Turbinas Pelton, Francis, Kaplan, Turgo, Crossflow
- Cálculo de velocidad específica
- Dimensionamiento de rodetes
- Curvas de eficiencia
- Recomendación automática

### 🏗️ Componentes
- Diseño de presa
- Toma de agua
- Tubería forzada
- Casa de máquinas
- Esquema visual de la central

### 📈 Resultados y Reportes
- Resumen técnico completo
- Gráficas de análisis
- Análisis económico (VAN, TIR, Payback)
- Exportación a PDF y Excel

## Instalación

### Requisitos
- Python 3.8 o superior
- pip

### Pasos

1. Clonar o descargar el proyecto

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

3. Ejecutar la aplicación:
```bash
python main.py
```

## Uso

1. **Curva de Caudales**: Ingrese los caudales mensuales o cargue datos desde archivo
2. **Cálculos Hidráulicos**: Configure los parámetros de la central (niveles, tubería, caudal)
3. **Selección de Turbina**: El sistema recomendará el tipo de turbina más adecuado
4. **Componentes**: Defina las características de cada componente
5. **Resultados**: Genere reportes y análisis completos

## Estructura del Proyecto

```
├── main.py                 # Punto de entrada
├── requirements.txt        # Dependencias
├── core/                   # Lógica de cálculos
│   ├── caudal_calculator.py
│   ├── hidraulica_calculator.py
│   └── turbina_selector.py
└── gui/                    # Interfaz gráfica
    ├── main_window.py
    └── tabs/
        ├── caudal_tab.py
        ├── hidraulica_tab.py
        ├── turbina_tab.py
        ├── componentes_tab.py
        └── resultados_tab.py
```

## Tecnologías

- **Python**: Lenguaje principal
- **Tkinter**: Interfaz gráfica
- **Matplotlib**: Visualización de datos
- **NumPy**: Cálculos numéricos
- **Pandas**: Manejo de datos

## Autor

Sistema desarrollado para el diseño de centrales hidroeléctricas

## Licencia

MIT License

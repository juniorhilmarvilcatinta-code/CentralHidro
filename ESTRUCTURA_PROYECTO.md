# 🏗️ Estructura del Proyecto

## Arquitectura del Sistema

El sistema sigue una arquitectura **MVC (Model-View-Controller)** adaptada:

```
├── main.py                          # Punto de entrada
├── core/                            # Lógica de negocio (Model)
│   ├── caudal_calculator.py        # Cálculos hidrológicos
│   ├── hidraulica_calculator.py    # Cálculos hidráulicos
│   └── turbina_selector.py         # Selección de turbinas
└── gui/                             # Interfaz gráfica (View)
    ├── main_window.py              # Ventana principal
    └── tabs/                        # Pestañas de la aplicación
        ├── caudal_tab.py
        ├── hidraulica_tab.py
        ├── turbina_tab.py
        ├── componentes_tab.py
        └── resultados_tab.py
```

---

## Descripción de Módulos

### 📁 core/

#### `caudal_calculator.py`
**Responsabilidad**: Análisis hidrológico y curvas de duración

**Clases**:
- `CaudalCalculator`: Clase principal

**Métodos principales**:
- `set_caudales_mensuales(caudales)`: Establece datos de entrada
- `cargar_datos(filename)`: Carga desde CSV/Excel
- `calcular_curva_duracion(num_puntos)`: Genera curva de duración
- `calcular_estadisticas()`: Calcula max, min, promedio, std
- `calcular_caudal_diseno(probabilidad)`: Obtiene Q para probabilidad dada
- `calcular_intervalos_frecuencia(num_intervalos)`: Genera intervalos

**Dependencias**:
- numpy: Cálculos numéricos
- pandas: Manejo de datos

---

#### `hidraulica_calculator.py`
**Responsabilidad**: Cálculos hidráulicos de la central

**Clases**:
- `HidraulicaCalculator`: Clase principal

**Atributos**:
- `g = 9.81`: Gravedad (m/s²)
- `rho = 1000`: Densidad agua (kg/m³)

**Métodos principales**:
- `calcular_salto_bruto(nivel_embalse, nivel_descarga)`: Hb
- `calcular_perdidas_tuberia(L, D, Q, rugosidad)`: Pérdidas fricción
- `calcular_perdidas_singulares(V, K)`: Pérdidas singulares
- `calcular_salto_neto(Hb, perdidas)`: Hn
- `calcular_potencia_hidraulica(Q, Hn)`: Ph (kW)
- `calcular_potencia_turbina(Q, Hn, ef_turbina)`: Pt (kW)
- `calcular_potencia_generador(Pt, ef_generador)`: Pe (kW)
- `calcular_velocidad_tuberia(Q, D)`: V (m/s)
- `calcular_golpe_ariete(V, L, t_cierre)`: ΔH
- `dimensionar_tuberia(Q, V_max)`: D óptimo

**Fórmulas implementadas**:
- Darcy-Weisbach para pérdidas por fricción
- Swamee-Jain para factor de fricción
- Allievi para golpe de ariete

---

#### `turbina_selector.py`
**Responsabilidad**: Selección y dimensionamiento de turbinas

**Clases**:
- `TurbinaSelector`: Clase principal

**Atributos**:
- `turbinas`: Diccionario con especificaciones de cada tipo

**Estructura de datos de turbinas**:
```python
{
    'Pelton': {
        'salto_min': 50,
        'salto_max': 1500,
        'caudal_min': 0.1,
        'caudal_max': 50,
        'eficiencia': 0.85,
        'velocidad_especifica_min': 5,
        'velocidad_especifica_max': 30,
        'descripcion': '...'
    },
    # ... otros tipos
}
```

**Métodos principales**:
- `calcular_velocidad_especifica(P, H, N)`: Ns
- `estimar_rpm(H)`: RPM típicas según salto
- `seleccionar_turbina(H, Q, P)`: Lista de turbinas recomendadas
- `calcular_dimensiones_rodete(tipo, H, Q)`: Dimensiones
- `calcular_curva_eficiencia(tipo, Q_nominal)`: Curva η vs Q

**Algoritmo de selección**:
1. Calcular Ns
2. Verificar rangos de H y Q
3. Asignar puntuación (0-100)
4. Ordenar por idoneidad

---

### 📁 gui/

#### `main_window.py`
**Responsabilidad**: Ventana principal y coordinación de pestañas

**Clases**:
- `MainWindow`: Clase principal

**Componentes**:
- Frame de título
- Notebook (pestañas)
- Barra de estado

**Pestañas creadas**:
1. CaudalTab
2. HidraulicaTab
3. TurbinaTab
4. ComponentesTab
5. ResultadosTab

---

#### `tabs/caudal_tab.py`
**Responsabilidad**: Interfaz para análisis de caudales

**Componentes UI**:
- Panel izquierdo: Entradas de datos
  - 12 campos para caudales mensuales
  - Botones: Cargar archivo, Calcular, Limpiar, Ejemplo
- Panel derecho: Visualización
  - 3 gráficas: Mensuales, Estadísticas, Curva duración
  - Texto de resultados

**Funcionalidades**:
- Entrada manual de caudales
- Carga desde CSV/Excel
- Datos de ejemplo predefinidos
- Generación de gráficas con matplotlib
- Cálculo de estadísticas

---

#### `tabs/hidraulica_tab.py`
**Responsabilidad**: Interfaz para cálculos hidráulicos

**Componentes UI**:
- Panel izquierdo: Parámetros
  - Niveles (embalse, descarga)
  - Tubería (L, D, rugosidad)
  - Caudal
  - Pérdidas singulares
  - Eficiencias
- Panel derecho: Resultados
  - Texto con resultados detallados
  - 2 gráficas: Distribución saltos, Flujo potencia

**Funcionalidades**:
- Cálculo completo de hidráulica
- Dimensionamiento automático de tubería
- Análisis de golpe de ariete
- Visualización de pérdidas y potencias

---

#### `tabs/turbina_tab.py`
**Responsabilidad**: Interfaz para selección de turbina

**Componentes UI**:
- Panel izquierdo: Parámetros y resultados
  - Entradas: H, Q, RPM
  - TreeView con turbinas recomendadas
- Panel derecho: Detalles
  - Texto con información técnica
  - 2 gráficas: Curva eficiencia, Comparación

**Funcionalidades**:
- Selección automática de turbina
- Cálculo de Ns
- Dimensionamiento de rodete
- Curvas de eficiencia
- Comparación entre tipos

---

#### `tabs/componentes_tab.py`
**Responsabilidad**: Interfaz para componentes de la central

**Componentes UI**:
- Panel izquierdo: Notebook con 4 pestañas
  - Presa
  - Toma de agua
  - Tubería forzada
  - Casa de máquinas
- Panel derecho: Esquema visual
  - Canvas de matplotlib
  - Dibujo de la central completa

**Funcionalidades**:
- Definición de características de componentes
- Generación de esquema visual
- Dibujo de: presa, embalse, toma, tubería, casa máquinas, descarga

---

#### `tabs/resultados_tab.py`
**Responsabilidad**: Interfaz para resultados y reportes

**Componentes UI**:
- Panel superior: Info del proyecto
- Panel central: Notebook con 3 pestañas
  - Resumen Técnico
  - Gráficas
  - Análisis Económico
- Panel inferior: Botones de exportación

**Funcionalidades**:
- Generación de resumen técnico completo
- 4 gráficas de análisis
- Cálculo de VAN, TIR, Payback
- Exportación a PDF/Excel (en desarrollo)

---

## Flujo de Datos

```
Usuario → GUI → Core → Cálculos → Resultados → GUI → Usuario
```

### Ejemplo: Cálculo de Potencia

1. Usuario ingresa datos en `hidraulica_tab.py`
2. Al hacer clic en "Calcular":
   - Se obtienen valores de los Entry widgets
   - Se llama a `HidraulicaCalculator`
   - Se ejecutan métodos de cálculo
   - Se obtienen resultados
3. Resultados se muestran en:
   - Text widget (valores numéricos)
   - Matplotlib canvas (gráficas)

---

## Dependencias

### Externas
```
numpy>=1.24.0          # Cálculos numéricos
matplotlib>=3.7.0      # Gráficas
pandas>=2.0.0          # Manejo de datos
scipy>=1.10.0          # Funciones científicas
pillow>=10.0.0         # Imágenes
```

### Internas
```
tkinter                # GUI (incluido en Python)
```

---

## Patrones de Diseño Utilizados

### 1. Separación de Responsabilidades
- **Core**: Lógica de negocio pura
- **GUI**: Solo presentación e interacción

### 2. Composición
- `MainWindow` compone múltiples tabs
- Cada tab es independiente

### 3. Encapsulación
- Cada calculadora encapsula sus fórmulas
- Métodos públicos bien definidos

---

## Extensibilidad

### Agregar Nueva Turbina

En `core/turbina_selector.py`:
```python
self.turbinas['NuevoTipo'] = {
    'salto_min': X,
    'salto_max': Y,
    'caudal_min': A,
    'caudal_max': B,
    'eficiencia': E,
    'velocidad_especifica_min': Ns1,
    'velocidad_especifica_max': Ns2,
    'descripcion': 'Descripción'
}
```

### Agregar Nueva Pestaña

1. Crear archivo en `gui/tabs/nueva_tab.py`
2. Definir clase `NuevaTab` con método `__init__(self, parent)`
3. En `gui/main_window.py`:
```python
from gui.tabs.nueva_tab import NuevaTab

self.nueva_tab = NuevaTab(self.notebook)
self.notebook.add(self.nueva_tab.frame, text='🆕 Nueva')
```

### Agregar Nueva Funcionalidad de Cálculo

1. Agregar método en clase correspondiente de `core/`
2. Llamar desde GUI cuando sea necesario
3. Actualizar visualización con resultados

---

## Testing (Futuro)

### Estructura Propuesta
```
tests/
├── test_caudal_calculator.py
├── test_hidraulica_calculator.py
└── test_turbina_selector.py
```

### Ejemplo de Test
```python
import unittest
from core.hidraulica_calculator import HidraulicaCalculator

class TestHidraulicaCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = HidraulicaCalculator()
    
    def test_salto_bruto(self):
        result = self.calc.calcular_salto_bruto(100, 10)
        self.assertEqual(result, 90)
    
    def test_potencia_hidraulica(self):
        result = self.calc.calcular_potencia_hidraulica(10, 85)
        self.assertAlmostEqual(result, 8338.5, places=1)
```

---

## Mejoras Futuras

### Corto Plazo
- [ ] Exportación a PDF funcional
- [ ] Exportación a Excel funcional
- [ ] Guardar/Cargar proyectos completos
- [ ] Validación de entradas más robusta

### Mediano Plazo
- [ ] Base de datos de proyectos
- [ ] Múltiples unidades generadoras
- [ ] Análisis de sensibilidad
- [ ] Optimización automática

### Largo Plazo
- [ ] Simulación dinámica
- [ ] Integración con GIS
- [ ] Análisis de impacto ambiental
- [ ] Módulo de mantenimiento predictivo

---

## Convenciones de Código

### Nombres
- Clases: `PascalCase`
- Métodos/funciones: `snake_case`
- Constantes: `UPPER_CASE`
- Variables: `snake_case`

### Documentación
- Docstrings en español
- Comentarios para lógica compleja
- Type hints cuando sea apropiado

### Formato
- Indentación: 4 espacios
- Líneas: máximo 100 caracteres
- Imports: agrupados y ordenados

---

## Contacto y Contribuciones

Para contribuir al proyecto:
1. Fork del repositorio
2. Crear branch para feature
3. Commit con mensajes descriptivos
4. Pull request con descripción detallada

---

**Versión**: 1.0  
**Última actualización**: Diciembre 2025

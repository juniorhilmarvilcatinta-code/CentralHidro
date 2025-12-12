# 📘 Manual de Usuario - Sistema de Centrales Hidroeléctricas

## Índice
1. [Introducción](#introducción)
2. [Instalación](#instalación)
3. [Interfaz Principal](#interfaz-principal)
4. [Módulos del Sistema](#módulos-del-sistema)
5. [Casos de Uso](#casos-de-uso)
6. [Fórmulas y Metodología](#fórmulas-y-metodología)

---

## Introducción

Este sistema es una herramienta completa para el diseño y análisis de centrales hidroeléctricas. Permite:

- ✅ Analizar caudales y generar curvas de duración
- ✅ Calcular parámetros hidráulicos (saltos, pérdidas, potencia)
- ✅ Seleccionar el tipo de turbina más adecuado
- ✅ Dimensionar componentes principales
- ✅ Generar reportes técnicos y análisis económico

---

## Instalación

### Opción 1: Instalación Automática (Windows)
1. Doble clic en `INSTALAR.bat`
2. Esperar a que termine la instalación
3. Doble clic en `EJECUTAR.bat`

### Opción 2: Instalación Manual
```bash
pip install -r requirements.txt
python main.py
```

---

## Interfaz Principal

La aplicación tiene 5 pestañas principales:

### 1. 📊 Curva de Caudales
**Propósito**: Analizar datos hidrológicos y determinar el caudal de diseño

**Entradas**:
- Caudales mensuales (m³/s) para los 12 meses del año
- O cargar desde archivo CSV/Excel

**Salidas**:
- Curva de duración de caudales
- Estadísticas (máximo, mínimo, promedio)
- Caudal de diseño (50% probabilidad de excedencia)

**Cómo usar**:
1. Ingresar caudales mensuales o usar "Cargar Datos de Ejemplo"
2. Clic en "Calcular"
3. Observar gráficas y resultados
4. Anotar el caudal de diseño para usar en siguientes pasos

---

### 2. 💧 Cálculos Hidráulicos
**Propósito**: Calcular saltos, pérdidas y potencia disponible

**Entradas**:
- Nivel del embalse (m)
- Nivel de descarga (m)
- Longitud de tubería (m)
- Diámetro de tubería (m)
- Rugosidad (mm)
- Caudal de diseño (m³/s)
- Coeficiente de pérdidas singulares
- Eficiencias de turbina y generador (%)

**Salidas**:
- Salto bruto y neto
- Pérdidas por fricción y singulares
- Velocidad en tubería
- Potencia hidráulica, en turbina y eléctrica
- Análisis de golpe de ariete

**Funciones especiales**:
- "Dimensionar Tubería": Calcula el diámetro óptimo según el caudal

**Fórmulas utilizadas**:
- Salto Bruto = Nivel Embalse - Nivel Descarga
- Pérdidas Fricción: Ecuación de Darcy-Weisbach
- Potencia Hidráulica = ρ × g × Q × H (kW)

---

### 3. ⚙️ Selección de Turbina
**Propósito**: Determinar el tipo de turbina más adecuado

**Entradas**:
- Salto neto (m)
- Caudal (m³/s)
- RPM (opcional)

**Salidas**:
- Lista de turbinas recomendadas con puntuación
- Detalles técnicos de cada turbina
- Dimensiones del rodete
- Curvas de eficiencia

**Tipos de turbinas disponibles**:
1. **Pelton**: Altos saltos (50-1500m), bajos caudales
2. **Francis**: Saltos medios (10-700m), caudales medios
3. **Kaplan**: Bajos saltos (2-70m), altos caudales
4. **Turgo**: Saltos medios (50-250m), alternativa a Pelton
5. **Crossflow**: Pequeñas centrales (5-200m)

**Criterios de selección**:
- Velocidad específica (Ns)
- Rangos de operación
- Eficiencia
- Costos relativos

---

### 4. 🏗️ Componentes
**Propósito**: Definir características de componentes principales

**Componentes incluidos**:

#### Presa
- Altura, longitud de corona
- Tipo: Gravedad, Arco, Contrafuerte, Tierra
- Volumen del embalse

#### Toma de Agua
- Tipo: Lateral, Frontal, Torre, Sumergida
- Dimensiones (ancho × alto)
- Sistema de rejillas

#### Tubería Forzada
- Material: Acero, PEAD, Hormigón, FRP
- Diámetro y espesor
- Longitud total
- Número de bloques de anclaje

#### Casa de Máquinas
- Tipo: Superficie, Subterránea, Semi-enterrada
- Dimensiones (largo × ancho × alto)
- Número de unidades generadoras

**Función especial**:
- "Generar Esquema Completo": Crea diagrama visual de la central

---

### 5. 📈 Resultados y Reportes
**Propósito**: Consolidar resultados y generar documentación

**Secciones**:

#### Resumen Técnico
- Información general del proyecto
- Parámetros hidráulicos consolidados
- Especificaciones de turbina
- Componentes principales
- Producción anual estimada

#### Gráficas
- Distribución de potencia
- Producción mensual
- Curvas de eficiencia
- Distribución de costos

#### Análisis Económico
**Entradas**:
- Costo de inversión (USD)
- Precio de energía (USD/kWh)
- Vida útil (años)
- Tasa de descuento (%)

**Salidas**:
- VAN (Valor Actual Neto)
- TIR (Tasa Interna de Retorno)
- Periodo de retorno (Payback)
- Análisis de viabilidad

**Funciones de exportación**:
- Exportar a PDF (en desarrollo)
- Exportar a Excel (en desarrollo)

---

## Casos de Uso

### Caso 1: Central de Alta Caída
**Características**:
- Salto: 300 m
- Caudal: 2 m³/s
- **Turbina recomendada**: Pelton
- **Potencia estimada**: ~5 MW

### Caso 2: Central de Mediana Caída
**Características**:
- Salto: 85 m
- Caudal: 10 m³/s
- **Turbina recomendada**: Francis
- **Potencia estimada**: ~7 MW

### Caso 3: Central de Baja Caída
**Características**:
- Salto: 15 m
- Caudal: 50 m³/s
- **Turbina recomendada**: Kaplan
- **Potencia estimada**: ~6 MW

---

## Fórmulas y Metodología

### Curva de Duración de Caudales
La curva de duración representa la probabilidad de que un caudal sea igualado o excedido.

**Procedimiento**:
1. Ordenar caudales de mayor a menor
2. Calcular probabilidad de excedencia: P = (m / (n+1)) × 100
3. Graficar Q vs P

**Caudal de diseño**: Típicamente se usa Q₅₀ (50% probabilidad)

### Cálculos Hidráulicos

#### Salto Bruto
```
Hb = Zembalse - Zdescarga
```

#### Pérdidas por Fricción (Darcy-Weisbach)
```
hf = f × (L/D) × (V²/2g)
```
Donde:
- f = factor de fricción (Swamee-Jain)
- L = longitud tubería
- D = diámetro
- V = velocidad
- g = 9.81 m/s²

#### Pérdidas Singulares
```
hs = K × (V²/2g)
```
Donde K = suma de coeficientes de pérdidas

#### Salto Neto
```
Hn = Hb - hf - hs
```

#### Potencia
```
Phidráulica = ρ × g × Q × Hn / 1000 (kW)
Pturbina = Phidráulica × ηturbina
Peléctrica = Pturbina × ηgenerador
```

### Velocidad Específica
```
Ns = N × √P / H^(5/4)
```
Donde:
- N = RPM
- P = Potencia (kW)
- H = Salto neto (m)

**Rangos típicos**:
- Pelton: 5-30
- Francis: 60-450
- Kaplan: 300-1000

### Dimensionamiento de Tubería
**Velocidad recomendada**: 3-5 m/s

```
D = √(4Q / πV)
```

### Golpe de Ariete (Allievi)
```
ΔH = (c × V) / g
```
Donde:
- c = celeridad de onda (~1000 m/s)
- V = velocidad inicial

---

## Recomendaciones de Diseño

### Salto Neto
- Pérdidas típicas: 3-8% del salto bruto
- Minimizar longitud de tubería
- Usar diámetros adecuados

### Selección de Turbina
- Considerar rango de operación
- Evaluar eficiencia en carga parcial
- Analizar costos de inversión y O&M

### Tubería Forzada
- Velocidad: 3-5 m/s (evitar cavitación)
- Espesor según presión máxima (incluir golpe de ariete)
- Bloques de anclaje en cambios de dirección

### Casa de Máquinas
- Espacio para mantenimiento
- Acceso para grúa puente
- Ventilación adecuada
- Sistema de drenaje

---

## Glosario

- **Salto Bruto**: Diferencia de nivel entre embalse y descarga
- **Salto Neto**: Salto bruto menos pérdidas
- **Caudal de Diseño**: Caudal para el cual se dimensiona la turbina
- **Velocidad Específica**: Parámetro para clasificar turbinas
- **Factor de Planta**: Relación entre energía real y teórica
- **VAN**: Valor Actual Neto, indicador de rentabilidad
- **TIR**: Tasa Interna de Retorno

---

## Soporte Técnico

Para consultas o reportar problemas:
- Revisar archivo README.md
- Consultar INICIO_RAPIDO.md
- Verificar que todas las dependencias estén instaladas

---

**Versión**: 1.0  
**Fecha**: Diciembre 2025  
**Desarrollado para**: Diseño de Centrales Hidroeléctricas

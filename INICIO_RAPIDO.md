# 🚀 Inicio Rápido - Sistema de Centrales Hidroeléctricas

## Instalación en 3 Pasos

### 1. Instalar Python
Si no tienes Python instalado, descárgalo desde: https://www.python.org/downloads/
(Versión 3.8 o superior)

### 2. Instalar Dependencias
Abre la terminal en la carpeta del proyecto y ejecuta:
```bash
pip install -r requirements.txt
```

### 3. Ejecutar el Programa
```bash
python main.py
```

## 📖 Guía de Uso Rápido

### Paso 1: Curva de Caudales
1. Ve a la pestaña "📊 Curva de Caudales"
2. Haz clic en "Cargar Datos de Ejemplo" para ver un ejemplo
3. O ingresa tus propios caudales mensuales
4. Haz clic en "Calcular"
5. Verás las gráficas y el caudal de diseño

### Paso 2: Cálculos Hidráulicos
1. Ve a la pestaña "💧 Cálculos Hidráulicos"
2. Ingresa:
   - Nivel del embalse (ej: 100 m)
   - Nivel de descarga (ej: 10 m)
   - Longitud de tubería (ej: 500 m)
   - Diámetro de tubería (ej: 1.2 m)
   - Caudal de diseño (del paso anterior)
3. Haz clic en "Calcular"
4. Obtendrás: salto neto, pérdidas, potencia

### Paso 3: Selección de Turbina
1. Ve a la pestaña "⚙️ Selección de Turbina"
2. Ingresa el salto neto y caudal (del paso anterior)
3. Haz clic en "Seleccionar Turbina"
4. El sistema te recomendará la mejor turbina
5. Haz clic en cada turbina para ver detalles

### Paso 4: Componentes
1. Ve a la pestaña "🏗️ Componentes"
2. Define las características de:
   - Presa
   - Toma de agua
   - Tubería forzada
   - Casa de máquinas
3. Haz clic en "Generar Esquema Completo"

### Paso 5: Resultados
1. Ve a la pestaña "📈 Resultados y Reportes"
2. Ingresa información del proyecto
3. Haz clic en "Generar Resumen" para ver el informe técnico
4. Haz clic en "Generar Gráficas" para visualizaciones
5. En "Análisis Económico" calcula la viabilidad del proyecto

## 💡 Consejos

- **Datos de Ejemplo**: Usa el botón "Cargar Datos de Ejemplo" para familiarizarte
- **Dimensionamiento**: Usa "Dimensionar Tubería" para obtener el diámetro óptimo
- **Turbinas**: El sistema recomienda automáticamente según tus parámetros
- **Gráficas**: Todas las pestañas tienen visualizaciones interactivas

## 🎯 Ejemplo Completo

Para una central típica:
- Salto bruto: 90 m
- Caudal de diseño: 10 m³/s
- Resultado: ~7 MW de potencia eléctrica
- Turbina recomendada: Francis

## ❓ Problemas Comunes

**Error al instalar dependencias:**
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**No se ven las gráficas:**
- Verifica que matplotlib esté instalado correctamente
- Reinicia la aplicación

**Valores incorrectos:**
- Verifica las unidades (metros, m³/s, kW)
- Usa punto (.) para decimales, no coma (,)

## 📞 Soporte

Para más información, consulta el archivo README.md

# 📐 Fórmulas Técnicas - Centrales Hidroeléctricas

## Índice
1. [Hidrología](#hidrología)
2. [Hidráulica](#hidráulica)
3. [Turbinas](#turbinas)
4. [Potencia y Energía](#potencia-y-energía)
5. [Análisis Económico](#análisis-económico)

---

## 1. Hidrología

### 1.1 Curva de Duración de Caudales

**Probabilidad de Excedencia**:
```
P(%) = (m / (n + 1)) × 100
```
Donde:
- m = orden del caudal (1 para el mayor)
- n = número total de datos

**Caudal de Diseño**:
- Q₅₀: Caudal con 50% de probabilidad de excedencia
- Q₉₅: Caudal ecológico (95% probabilidad)

### 1.2 Estadísticas

**Caudal Promedio**:
```
Q̄ = (1/n) × Σ Qᵢ
```

**Desviación Estándar**:
```
σ = √[(1/n) × Σ(Qᵢ - Q̄)²]
```

**Coeficiente de Variación**:
```
CV = σ / Q̄
```

---

## 2. Hidráulica

### 2.1 Saltos

**Salto Bruto**:
```
Hb = Zembalse - Zdescarga
```

**Salto Neto**:
```
Hn = Hb - hf - hs - hv
```
Donde:
- hf = pérdidas por fricción
- hs = pérdidas singulares
- hv = pérdida por velocidad de salida

### 2.2 Pérdidas por Fricción

**Ecuación de Darcy-Weisbach**:
```
hf = f × (L/D) × (V²/2g)
```

**Factor de Fricción (Swamee-Jain)**:
```
f = 0.25 / [log₁₀(ε/3.7D + 5.74/Re⁰·⁹)]²
```
Donde:
- ε = rugosidad absoluta (m)
- D = diámetro (m)
- Re = número de Reynolds

**Número de Reynolds**:
```
Re = (V × D) / ν
```
Donde:
- ν = viscosidad cinemática (≈ 1.004×10⁻⁶ m²/s a 20°C)

**Rugosidad Típica**:
- Acero nuevo: 0.05 mm
- Acero usado: 0.15-0.20 mm
- Hormigón: 0.3-3.0 mm
- PEAD: 0.007 mm

### 2.3 Pérdidas Singulares

**Fórmula General**:
```
hs = K × (V²/2g)
```

**Coeficientes K Típicos**:
- Entrada: 0.5
- Salida: 1.0
- Codo 90°: 0.9
- Codo 45°: 0.4
- Válvula compuerta abierta: 0.2
- Válvula mariposa: 0.3-1.5
- Rejilla: 1.0-3.0
- Expansión brusca: 1.0
- Contracción brusca: 0.5

### 2.4 Velocidad en Tubería

**Velocidad**:
```
V = Q / A = Q / (π × D²/4)
```

**Velocidades Recomendadas**:
- Mínima: 0.6 m/s (evitar sedimentación)
- Óptima: 3-5 m/s
- Máxima: 6 m/s (evitar erosión)

### 2.5 Golpe de Ariete

**Sobrepresión (Allievi)**:
```
ΔH = (c × ΔV) / g
```

**Celeridad de la Onda**:
```
c = √(K/ρ) / √[1 + (K/E) × (D/e)]
```
Donde:
- K = módulo de compresibilidad del agua (2.1×10⁹ Pa)
- ρ = densidad del agua (1000 kg/m³)
- E = módulo de elasticidad del material
- D = diámetro interno
- e = espesor de pared

**Celeridad Aproximada**:
- Acero: 1000-1200 m/s
- Hormigón: 1000-1100 m/s
- PEAD: 300-400 m/s

**Presión Máxima**:
```
Pmáx = ρ × g × (Hb + ΔH)
```

### 2.6 Espesor de Tubería

**Fórmula de Barlow**:
```
e = (P × D) / (2 × σ × η)
```
Donde:
- P = presión interna (Pa)
- D = diámetro (m)
- σ = esfuerzo admisible del material (Pa)
- η = eficiencia de junta (0.85-1.0)

---

## 3. Turbinas

### 3.1 Velocidad Específica

**Definición**:
```
Ns = N × √P / H^(5/4)
```
Donde:
- N = velocidad de rotación (RPM)
- P = potencia (kW)
- H = salto neto (m)

**Clasificación por Ns**:
- Pelton: 5-30
- Turgo: 20-70
- Francis lenta: 60-150
- Francis normal: 150-300
- Francis rápida: 300-450
- Kaplan: 300-1000
- Crossflow: 20-200

### 3.2 Turbina Pelton

**Velocidad del Chorro**:
```
Vc = Cv × √(2 × g × Hn)
```
Donde Cv = 0.97-0.99 (coeficiente de velocidad)

**Velocidad Periférica Óptima**:
```
U = 0.45-0.48 × Vc
```

**Diámetro del Rodete**:
```
D = (60 × U) / (π × N)
```

**Diámetro del Inyector**:
```
d = √(4Q / (π × Vc))
```

**Número de Inyectores**:
```
n = Q / Qmax_por_inyector
```
Típicamente: Qmax ≈ 2-3 m³/s por inyector

**Eficiencia**:
```
η = 0.85-0.90 (punto óptimo)
```

### 3.3 Turbina Francis

**Velocidad Periférica**:
```
U = 0.65-0.75 × √(2 × g × Hn)
```

**Diámetro del Rodete**:
```
D = (60 × U) / (π × N)
```

**Altura del Rodete**:
```
h ≈ 0.3-0.5 × D
```

**Eficiencia**:
```
η = 0.88-0.93 (punto óptimo)
```

### 3.4 Turbina Kaplan

**Velocidad Periférica**:
```
U = 0.55-0.65 × √(2 × g × Hn)
```

**Diámetro del Rodete**:
```
D = (60 × U) / (π × N)
```

**Número de Álabes**:
- D < 2 m: 4 álabes
- 2 m < D < 4 m: 5-6 álabes
- D > 4 m: 6-8 álabes

**Eficiencia**:
```
η = 0.85-0.92 (punto óptimo)
```

### 3.5 RPM Sincrónicas

**Para generadores síncronos (60 Hz)**:
```
N = (120 × f) / p
```
Donde:
- f = frecuencia (60 Hz)
- p = número de pares de polos

**RPM Estándar (60 Hz)**:
- 2 polos: 3600 RPM
- 4 polos: 1800 RPM
- 6 polos: 1200 RPM
- 8 polos: 900 RPM
- 10 polos: 720 RPM
- 12 polos: 600 RPM
- 16 polos: 450 RPM
- 20 polos: 360 RPM
- 24 polos: 300 RPM

---

## 4. Potencia y Energía

### 4.1 Potencia Hidráulica

**Potencia Disponible**:
```
Ph = ρ × g × Q × Hn / 1000 (kW)
```
Donde:
- ρ = 1000 kg/m³
- g = 9.81 m/s²
- Q = caudal (m³/s)
- Hn = salto neto (m)

**Simplificado**:
```
Ph ≈ 9.81 × Q × Hn (kW)
```

### 4.2 Potencia en el Eje

**Potencia de la Turbina**:
```
Pt = Ph × ηt
```
Donde ηt = eficiencia de la turbina

### 4.3 Potencia Eléctrica

**Potencia del Generador**:
```
Pe = Pt × ηg × ηtr
```
Donde:
- ηg = eficiencia del generador (0.94-0.98)
- ηtr = eficiencia del transformador (0.97-0.99)

**Eficiencia Global**:
```
ηglobal = ηt × ηg × ηtr
```
Típicamente: 0.80-0.88

### 4.4 Energía Anual

**Energía Producida**:
```
E = Pe × h × 365 (kWh/año)
```
Donde h = horas equivalentes por día

**Con Curva de Duración**:
```
E = Σ(Pi × ti)
```
Donde:
- Pi = potencia en intervalo i
- ti = tiempo en intervalo i

**Factor de Planta**:
```
FP = Ereal / (Pinstalada × 8760)
```
Típicamente: 0.40-0.75

---

## 5. Análisis Económico

### 5.1 Costos de Inversión

**Costo Específico**:
```
Ce = Cinversión / Pinstalada (USD/kW)
```

**Rangos Típicos**:
- Pequeñas (<1 MW): 3000-5000 USD/kW
- Medianas (1-10 MW): 2000-3500 USD/kW
- Grandes (>10 MW): 1500-2500 USD/kW

**Distribución Típica**:
- Obra civil: 40-50%
- Equipos electromecánicos: 30-40%
- Equipos eléctricos: 10-15%
- Ingeniería y otros: 10-15%

### 5.2 Costos de O&M

**Costo Anual**:
```
COM = α × Cinversión
```
Donde α = 1.5-3.0% (típicamente 2%)

### 5.3 Ingresos

**Ingreso Anual**:
```
I = E × Pe
```
Donde:
- E = energía anual (kWh)
- Pe = precio de energía (USD/kWh)

### 5.4 Valor Actual Neto (VAN)

**Fórmula**:
```
VAN = -C₀ + Σ[FCt / (1+r)^t]
```
Donde:
- C₀ = inversión inicial
- FCt = flujo de caja en año t
- r = tasa de descuento
- t = año (1 a n)

**Flujo de Caja**:
```
FC = Ingresos - Costos O&M - Impuestos
```

**Criterio**:
- VAN > 0: Proyecto viable
- VAN < 0: Proyecto no viable

### 5.5 Tasa Interna de Retorno (TIR)

**Definición**:
```
0 = -C₀ + Σ[FCt / (1+TIR)^t]
```

**Criterio**:
- TIR > tasa de descuento: Proyecto viable
- TIR < tasa de descuento: Proyecto no viable

### 5.6 Periodo de Retorno (Payback)

**Simple**:
```
Payback = Cinversión / FCpromedio
```

**Descontado**:
```
Σ[FCt / (1+r)^t] = Cinversión
```

### 5.7 Costo Nivelado de Energía (LCOE)

**Fórmula**:
```
LCOE = Σ[Ct / (1+r)^t] / Σ[Et / (1+r)^t]
```
Donde:
- Ct = costos en año t
- Et = energía producida en año t

---

## 6. Parámetros de Referencia

### 6.1 Constantes Físicas

- Densidad del agua: ρ = 1000 kg/m³
- Gravedad: g = 9.81 m/s²
- Viscosidad cinemática (20°C): ν = 1.004×10⁻⁶ m²/s
- Módulo compresibilidad agua: K = 2.1×10⁹ Pa

### 6.2 Materiales

**Acero**:
- Módulo elasticidad: E = 2.1×10¹¹ Pa
- Esfuerzo admisible: σ = 140-160 MPa
- Rugosidad: ε = 0.05-0.20 mm

**Hormigón**:
- Módulo elasticidad: E = 2.5×10¹⁰ Pa
- Rugosidad: ε = 0.3-3.0 mm

**PEAD**:
- Módulo elasticidad: E = 1.0×10⁹ Pa
- Rugosidad: ε = 0.007 mm

### 6.3 Eficiencias Típicas

- Turbina Pelton: 85-90%
- Turbina Francis: 88-93%
- Turbina Kaplan: 85-92%
- Generador: 94-98%
- Transformador: 97-99%
- Transmisión mecánica: 98-99%

---

## Referencias

1. "Turbomáquinas Hidráulicas" - Claudio Mataix
2. "Micro-Hydropower Systems" - ESHA (European Small Hydropower Association)
3. "Design of Small Dams" - USBR (US Bureau of Reclamation)
4. "Hydraulic Design of Hydroelectric Power Plants" - IEC Standards
5. "Hydropower Engineering Handbook" - John S. Gulliver

---

**Nota**: Todas las fórmulas están implementadas en el código del sistema.
Para más detalles, consultar los archivos en la carpeta `core/`.

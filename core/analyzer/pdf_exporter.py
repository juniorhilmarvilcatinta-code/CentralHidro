
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as ReportLabImage, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.charts.barcharts import VerticalBarChart
from datetime import datetime
import os

class AnalyzerPDFExporter:
    def __init__(self, output_path):
        self.output_path = output_path
        self.styles = getSampleStyleSheet()
        self.setup_styles()
        # Assets path
        self.assets_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'assets', 'images')

    def setup_styles(self):
        # Custom Styles
        self.title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=30,
            alignment=1 # Center
        )
        self.subtitle_style = ParagraphStyle(
            'CustomSubtitle',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#34495e'),
            spaceAfter=12,
            spaceBefore=12
        )
        self.normal_style = self.styles['Normal']
        self.normal_style.fontSize = 10
        self.normal_style.leading = 14
        
        self.viability_style_good = ParagraphStyle(
            'Viable',
            parent=self.styles['Heading1'],
            fontSize=16,
            textColor=colors.HexColor('#27ae60'),
            alignment=1,
            spaceBefore=20,
            spaceAfter=20
        )
        self.viability_style_bad = ParagraphStyle(
            'NotViable',
            parent=self.styles['Heading1'],
            fontSize=16,
            textColor=colors.HexColor('#c0392b'),
            alignment=1,
            spaceBefore=20,
            spaceAfter=20
        )

    def generate_report(self, data):
        """
        Generates the PDF report based on the data dictionary, following the 15-step engineering process.
        """
        doc = SimpleDocTemplate(
            self.output_path,
            pagesize=A4,
            rightMargin=72, leftMargin=72,
            topMargin=72, bottomMargin=72
        )
        
        story = []
        
        # --- TITLE PAGE ---
        story.append(Paragraph("INFORME INTEGRAL DE DISEÑO DE CENTRAL HIDROELÉCTRICA", self.title_style))
        story.append(Paragraph(f"Proyecto: {data['meta']['proyecto']}", self.styles['Title']))
        story.append(Spacer(1, 12))
        story.append(Paragraph(f"Ubicación: {data['meta']['ubicacion']}", self.normal_style))
        story.append(Paragraph(f"Fecha de Emisión: {datetime.now().strftime('%Y-%m-%d %H:%M')}", self.normal_style))
        story.append(Spacer(1, 12))
        
        # Additional Info
        tipo_inst = data['meta'].get('tipo_instalacion', 'Central Hidroeléctrica')
        tecno = data['meta'].get('tecnologia', 'Hidroeléctrica')
        story.append(Paragraph(f"Tipo de Instalación: <b>{tipo_inst}</b>", self.normal_style))
        story.append(Paragraph(f"Tecnología: <b>{tecno}</b>", self.normal_style))
        
        # --- COVER IMAGE BASED ON TECHNOLOGY ---
        cover_map = {
            'Hidroeléctrica': 'hydro.png',
            'Central Hidroeléctrica': 'hydro.png',
            'Solar Fotovoltaica': 'solar.png',
            'Planta Solar': 'solar.png',
            'Eólica': 'wind.png',
            'Parque Eólico': 'wind.png',
            'Industria': 'industria.png',
            'Vivienda': 'vivienda.png'
        }
        
        # Buscar coincidencia parcial o exacta
        cover_img_name = None
        for key, val in cover_map.items():
            if key in tecno or key in tipo_inst:
                cover_img_name = val
                break
        
        # Fallback default
        if not cover_img_name: 
            cover_img_name = 'hydro.png'

        cover_path = os.path.join(self.assets_path, cover_img_name)
        
        if os.path.exists(cover_path):
            try:
                story.append(Spacer(1, 12))
                # Imagen grande centrada
                img = ReportLabImage(cover_path, width=6*inch, height=4*inch)
                story.append(img)
            except Exception as e:
                print(f"Error loading cover image: {e}")
        # ---------------------------------------

        story.append(Spacer(1, 24))
        
        # Viability Badge
        is_viable = data['financiero']['npv'] > 0
        viability_text = "✔️ PROYECTO VIABLE" if is_viable else "❌ PROYECTO NO VIABLE"
        style = self.viability_style_good if is_viable else self.viability_style_bad
        story.append(Paragraph(viability_text, style))
        
        story.append(Spacer(1, 24))
        story.append(Paragraph("Este informe sigue la metodología estandarizada de 15 pasos para el diseño de centrales hidroeléctricas, abarcando desde la identificación del sitio hasta la evaluación financiera.", self.normal_style))
        story.append(PageBreak())

        # --- PROCESS STEPS ---

        # 1. Identificación y Selección del Sitio
        story.append(Paragraph("1. Identificación y Selección del Sitio", self.subtitle_style))
        story.append(Paragraph("<i>Objetivo: Encontrar tramos con suficiente cauce y salto neto (head) y acceso.</i>", self.styles['Italic']))
        story.append(Spacer(1, 6))
        if 'map_image' in data['meta'] and data['meta']['map_image'] and os.path.exists(data['meta']['map_image']):
            try:
                img = ReportLabImage(data['meta']['map_image'], width=5*inch, height=2.5*inch)
                story.append(img)
                story.append(Paragraph("Mapa: Ubicación Geográfica del Proyecto", self.normal_style))
            except: pass
        
        # Coordinates table
        geo = data['detalles'].get('geo_ubicacion', {}) or {'latitud': '-', 'longitud': '-'}
        t_geo = self._create_simple_table([['Latitud', str(geo.get('latitud'))], ['Longitud', str(geo.get('longitud'))]])
        story.append(t_geo)
        story.append(Spacer(1, 12))

        # 2. Estudio Hidrológico
        story.append(Paragraph("2. Estudio Hidrológico", self.subtitle_style))
        story.append(Paragraph("Análisis de recursos hídricos disponibles.", self.normal_style))
        self._add_caudales_detail(story, data['detalles'].get('caudales', {}))

        # 3. Estudio Geológico y Geotécnico
        story.append(Paragraph("3. Estudio Geológico y Geotécnico", self.subtitle_style))
        story.append(Paragraph("<i>Reconocimiento geológico y verificación de capacidad portante.</i>", self.styles['Italic']))
        
        geo_data = data['detalles'].get('civil', {}).get('geotecnia', {})
        if geo_data:
            story.append(Paragraph(f"Método de Cálculo: Terzaghi", self.normal_style))
            story.append(self._create_simple_table(self._dict_to_lists(geo_data)))
        else:
            story.append(Paragraph("Datos específicos de geotecnia no ingresados.", self.normal_style))
        story.append(Spacer(1, 12))

        # 4. Esquema Hidráulico y Salto
        story.append(Paragraph("4. Determinación del Salto y Esquema Hidráulico", self.subtitle_style))
        story.append(Paragraph("<i>Cálculo de salto bruto y neto descontando pérdidas.</i>", self.styles['Italic']))
        
        hidro = data['detalles'].get('hidraulica', {})
        if hidro:
             data_h = [
                 ['Salto Bruto (Hb)', f"{hidro.get('salto_bruto',0):.2f} m"],
                 ['Pérdidas Totales (hf)', f"{hidro.get('perdidas_totales',0):.2f} m"],
                 ['Salto Neto (Hn)', f"{hidro.get('salto_neto',0):.2f} m"],
                 ['Caudal Diseño (Q)', f"{hidro.get('caudal',0):.2f} m³/s"]
             ]
             story.append(self._create_simple_table(data_h))
        story.append(Spacer(1, 12))

        # 5. Selección de Tecnología
        story.append(Paragraph("5. Selección de Tecnología (Turbina)", self.subtitle_style))
        turb = data['detalles'].get('turbina', {})
        if turb:
            story.append(Paragraph(f"Tecnología Seleccionada: <b>Turbina {turb.get('tipo', 'Genérica')}</b>", self.normal_style))
            
            # --- IMAGEN REFERENCIAL DE TURBINA ---
            t_type = turb.get('tipo', '').lower()
            t_img_name = None
            if 'pelton' in t_type: t_img_name = 'pelton.png'
            elif 'francis' in t_type: t_img_name = 'francis.png'
            elif 'kaplan' in t_type: t_img_name = 'kaplan.png'
            
            if t_img_name:
                t_path = os.path.join(self.assets_path, t_img_name)
                # Debug print
                print(f"Buscando imagen turbina en: {t_path}")
                if os.path.exists(t_path):
                    try:
                        img = ReportLabImage(t_path, width=4*inch, height=3*inch)
                        story.append(img)
                        story.append(Paragraph(f"Figura: Esquema Referencial Turbina {turb.get('tipo', '')}", self.styles['Italic']))
                        story.append(Spacer(1, 6))
                    except Exception as e:
                        print(f"Error loading turbine image: {e}")
                else:
                    print("Imagen no encontrada")
            # -------------------------------------

            story.append(self._create_simple_table(self._dict_to_lists(turb)))
        story.append(Spacer(1, 12))

        # 6. Cálculo de Potencia y Energía
        story.append(Paragraph("6. Cálculo de Potencia y Energía", self.subtitle_style))
        story.append(Paragraph("<i>Aplicación de la fórmula fundamental de potencia hidroeléctrica.</i>", self.normal_style))
        
        # Methodology text/formula
        formula_img = """
        <b>Fórmula:</b> P = ρ · g · Q · H · η<br/>
        Donde:<br/>
        • ρ = 1000 kg/m³<br/>
        • g = 9.81 m/s²<br/>
        • Q = Caudal (m³/s)<br/>
        • H = Salto Neto (m)<br/>
        • η = Eficiencia Global<br/>
        """
        story.append(Paragraph(formula_img, self.normal_style))
        
        p_res = data['energia']['resultados']
        if p_res:
             data_p = [
                 ['Potencia Instalada', f"{p_res.get('potencia_instalada_kw',0):,.2f} kW"],
                 ['Energía Anual Estimada', f"{p_res.get('energia_anual_mwh',0):,.2f} MWh/año"],
                 ['Factor de Planta', f"{p_res.get('factor_planta',0):.1f} %"]
             ]
             story.append(self._create_simple_table(data_p))
        story.append(Spacer(1, 12))

        # 7. Diseño Civil y Estructural (Presa)
        story.append(Paragraph("7. Diseño Civil (Presa y Estructuras)", self.subtitle_style))
        civil = data['detalles'].get('civil', {}).get('presa', {})
        if civil:
            story.append(Paragraph(f"Verificación de Estabilidad: {'ESTABLE' if civil.get('es_estable') else 'REVISAR'}", self.normal_style))
            story.append(self._create_simple_table(self._dict_to_lists(civil)))
        else:
            story.append(Paragraph("Diseño preliminar de estructuras.", self.normal_style))
        story.append(Spacer(1, 12))

        # 8. Diseño del Conducto Forzado (Penstock)
        story.append(Paragraph("8. Diseño del Conducto Forzado", self.subtitle_style))
        story.append(Paragraph("<i>Dimensionamiento para limitar pérdidas y cálculo de espesor.</i>", self.styles['Italic']))
        tub = data['detalles'].get('civil', {}).get('tuberia', {})
        if tub:
            story.append(Paragraph("Criterio: Fórmula de Barlow para presión interna.", self.normal_style))
            story.append(self._create_simple_table(self._dict_to_lists(tub)))
            if 'velocidad_tuberia' in hidro:
                story.append(Paragraph(f"Velocidad de flujo: {hidro.get('velocidad_tuberia',0):.2f} m/s", self.normal_style))
        story.append(Spacer(1, 12))

        # 9. Diseño Electromecánico
        story.append(Paragraph("9. Diseño Electromecánico", self.subtitle_style))
        electro = data['detalles'].get('electromecanica', {})
        if electro:
            if 'generador' in electro:
                story.append(Paragraph("<b>Generador:</b>", self.normal_style))
                story.append(self._create_simple_table(self._dict_to_lists(electro['generador'])))
            if 'transformador' in electro:
                story.append(Paragraph("<b>Transformador:</b>", self.normal_style))
                story.append(self._create_simple_table(self._dict_to_lists(electro['transformador'])))

        # 10. Análisis Ambiental
        story.append(Paragraph("10. Análisis Ambiental (ESIA)", self.subtitle_style))
        story.append(Paragraph("<i>Impacto sobre ecosistemas y reducción de huella de carbono.</i>", self.styles['Italic']))
        env = data['ambiental']
        if env:
            data_e = [
                ['Emisiones CO2 Evitadas', f"{env.get('reduccion_tco2_anual',0):,.1f} ton/año"],
                ['Equivalente Autos', f"{env.get('autos_equivalentes',0):,.0f} unid."],
                ['Equivalente Bosque', f"{env.get('hectareas_bosque',0):,.0f} has"]
            ]
            story.append(self._create_simple_table(data_e))
        
        gestion = data['detalles'].get('gestion', {})
        if 'ambiental' in gestion and gestion['ambiental']:
             story.append(Paragraph(f"Nivel Impacto: {gestion['ambiental'].get('Nivel_Impacto','-')}", self.normal_style))
        story.append(Spacer(1, 12))

        # 11. Seguridad Hidráulica
        story.append(Paragraph("11. Análisis de Seguridad Hidráulica", self.subtitle_style))
        story.append(Paragraph("Dimensionamiento de vertedero para eventos extremos.", self.normal_style))
        if 'seguridad' in gestion and gestion['seguridad']:
            story.append(self._create_simple_table(self._dict_to_lists(gestion['seguridad'])))
        else:
             story.append(Paragraph("Recomendación: Realizar modelamiento de rotura de presa y análisis de crecidas máximas probables.", self.normal_style))
        story.append(Spacer(1, 12))

        # 12. Evaluación Económica
        story.append(Paragraph("12. Evaluación Económica y Financiera", self.subtitle_style))
        fin = data['financiero']
        res_fin_text = f"""
        <b>CAPEX (Inversión):</b> $ {data['inputs_resumen'].get('inversion_total',0):,.2f}<br/>
        <b>VAN (NPV):</b> $ {fin['npv']:,.2f}<br/>
        <b>TIR (IRR):</b> {fin['irr']}%<br/>
        """
        story.append(Paragraph(res_fin_text, self.normal_style))
        
        if 'reporte_extras' in data and data['reporte_extras'].get('sensibilidad_img'):
            story.append(Spacer(1, 10))
            story.append(Paragraph("Análisis de Sensibilidad", self.subtitle_style))
            try:
                img_path = data['reporte_extras']['sensibilidad_img']
                t_tipo = data['reporte_extras'].get('sensibilidad_tipo', 'General')
                story.append(Paragraph(f"Gráfica de Sensibilidad: {t_tipo}", self.normal_style))
                
                if os.path.exists(img_path):
                    img = ReportLabImage(img_path, width=6*inch, height=4*inch)
                    story.append(img)
            except Exception as e:
                print(f"Error agregando sensibilidad al pdf: {e}")
            story.append(Spacer(1, 12))

        # Cash Flow Chart
        if 'flujo_caja' in fin:
            story.append(Spacer(1, 10))
            raw_flows = fin['flujo_caja']
            years_to_plot = min(len(raw_flows), 15)
            data_plot = [raw_flows[:years_to_plot]]
            
            drawing = Drawing(400, 150)
            bc = VerticalBarChart()
            bc.x = 50; bc.y = 20; bc.height = 120; bc.width = 300
            bc.data = data_plot
            bc.barWidth = 10
            # Simple scaling logic
            min_y = min(min(raw_flows), 0); max_y = max(max(raw_flows), 0)
            bc.valueAxis.valueMin = min_y * 1.1; bc.valueAxis.valueMax = max_y * 1.1
            bc.categoryAxis.categoryNames = [str(i) for i in range(years_to_plot)]
            bc.bars[0].fillColor = colors.HexColor('#2980b9')
            drawing.add(bc)
            story.append(drawing)
            story.append(Paragraph("Flujo de Caja Acumulado (Primeros 15 años)", self.styles['Italic']))
            story.append(Spacer(1, 12))

        # --- RESUMEN DE GRÁFICAS DEL SISTEMA ---
        if 'graph_image' in data['meta'] and data['meta']['graph_image'] and os.path.exists(data['meta']['graph_image']):
             story.append(PageBreak())
             story.append(Paragraph("Anexo Gráfico: Resumen de Indicadores", self.subtitle_style))
             try:
                 img = ReportLabImage(data['meta']['graph_image'], width=7*inch, height=5*inch)
                 story.append(img)
             except Exception as e:
                 print(f"Error adding summary graphs: {e}") 
        
        # 13, 14, 15 - Text placeholders for comprehensive report
        story.append(Paragraph("13. Permisos y Contratación", self.subtitle_style))
        story.append(Paragraph("• Tramitar concesiones de uso de agua y permisos ambientales.<br/>• Preparar licitaciones para obra civil y equipos electromecánicos.", self.normal_style))
        
        story.append(Paragraph("14. Construcción y Puesta en Marcha", self.subtitle_style))
        story.append(Paragraph("• Cronograma de ejecución y supervisión de obra.<br/>• Pruebas en seco y en húmedo (comisionamiento).", self.normal_style))
        if 'cronograma' in gestion and gestion['cronograma']:
             story.append(Paragraph(f"Estimación Tiempo: {gestion['cronograma'].get('tiempo_total_meses','-')} meses", self.normal_style))

        story.append(Paragraph("15. Monitoreo y Verificación", self.subtitle_style))
        story.append(Paragraph("• Implementación de instrumentación SCADA.<br/>• Comparación de producción real vs estimada.", self.normal_style))

        # Footer Section (Removed manual paragraph to use standardized footer)
        # story.append(Spacer(1, 30))
        # story.append(Paragraph("Generado por CentralHidro V.2 ...", ...))
        
        # Build with Header/Footer
        doc.build(story, onFirstPage=self._add_header_footer, onLaterPages=self._add_header_footer)

    def _add_header_footer(self, canvas, doc):
        """
        Adds standard header and footer to each page
        """
        canvas.saveState()
        w, h = A4
        
        # Header
        canvas.setFont('Helvetica-Oblique', 8)
        canvas.setFillColor(colors.HexColor('#7f8c8d'))
        canvas.drawString(72, h - 30, "Sistema de Diseño CentralHidro V.2 - Informe Técnico Integral")
        canvas.line(72, h - 35, w - 72, h - 35)
        
        # Footer
        canvas.setFont('Helvetica', 8)
        canvas.drawString(72, 30, f"Fecha: {datetime.now().strftime('%Y-%m-%d')}")
        canvas.drawRightString(w - 72, 30, f"Página {canvas.getPageNumber()}")
        
        canvas.restoreState()

    def _dict_to_lists(self, dictionary, title_key="Parámetro", title_val="Valor"):
        """Convierte diccionario plano a lista de listas para tabla"""
        data = [[title_key, title_val]]
        for k, v in dictionary.items():
            k_fmt = k.replace('_', ' ').title()
            v_fmt = str(v)
            if isinstance(v, float):
                v_fmt = f"{v:.2f}"
            data.append([k_fmt, v_fmt])
        return data

    def _create_simple_table(self, data_list):
        t = Table(data_list, colWidths=[3.5*inch, 2*inch])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (1, 0), colors.HexColor('#7f8c8d')),
            ('TEXTCOLOR', (0, 0), (1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('GRID', (0,0), (-1,-1), 1, colors.grey),
            ('FONTSIZE', (0, 0),(-1, -1), 9)
        ]))
        return t

    def _add_caudales_detail(self, story, caudales_data):
        # Removed PageBreak and Title (handled in main loop as Step 2)
        if caudales_data:
            # Resumen
            story.append(Paragraph("<b>Parámetros Hidrológicos:</b>", self.normal_style))
            resumen_data = [
                ['Caudal de Diseño (Q_dis)', f"{caudales_data.get('caudal_diseno', 0):.2f} m³/s"],
                ['Caudal Máximo', f"{caudales_data.get('caudal_max', 0):.2f} m³/s"],
                ['Caudal Mínimo', f"{caudales_data.get('caudal_min', 0):.2f} m³/s"],
                ['Caudal Promedio', f"{caudales_data.get('caudal_promedio', 0):.2f} m³/s"]
            ]
            story.append(self._create_simple_table(resumen_data))
            story.append(Spacer(1, 10))
            
            # Mensuales
            if 'mensuales' in caudales_data and caudales_data['mensuales']:
                story.append(Paragraph("<b>Serie Hidrológica Mensual (Caudales Promedio):</b>", self.normal_style))
                meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
                valores = caudales_data['mensuales']
                
                # Crear tabla ancha
                row_meses = ['Mes'] + meses
                row_val = ['Q (m³/s)'] + [f"{v:.1f}" for v in valores]
                
                t_mensual = Table([row_meses, row_val], colWidths=[0.8*inch] + [0.5*inch]*12)
                t_mensual.setStyle(TableStyle([
                    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#95a5a6')),
                    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
                    ('GRID', (0,0), (-1,-1), 1, colors.grey),
                    ('FONTSIZE', (0,0), (-1,-1), 7),
                    ('ALIGN', (1,0), (-1,-1), 'CENTER')
                ]))
                story.append(t_mensual)
            story.append(Spacer(1, 15))

    def _add_hydraulic_detail(self, story, hidro_data, turb_data):
         # Content for Step 4 & 5 is actually split in main loop. 
         # This method is now DEPRECATED/UNUSED by the new main loop logic, 
         # but we keep it safe or refactor it.
         # Actually, the main loop uses logic INLINE for steps 4, 5, 6.
         # So we simply pass here or remove if we trust the main loop replacement.
         # For safety, I will leave it empty or comment it out since main loop does the work.
         pass
         
    def _add_civil_detail(self, story, civil_data):
        # Content for Step 7 (Presa) & 8 (Tuberia) is mostly inline in main loop too,
        # EXCEPT specific sub-tables.
        # But wait, looking at my previous edit (Step 146 replacement), I see I INLINED the logic for Steps 3, 4, 5, 6, 7, 8.
        # So I don't need these helper methods to add TITLES or PAGE BREAKS at all.
        # But wait, I might have missed reusing them for specific table formatting?
        # A quick check of Step 146 replacement shows I used `self._create_simple_table` directly.
        # So these methods are largely obsolete or causing duplicates if called.
        # HOWEVER, the 'main' loop calls them?
        # Let's check the main loop (generate_report) in the file content I just read (Step 153).
        # In Step 153, lines 112: `self._add_caudales_detail(story, ...)`
        # Lines 199-218: Inline logic for Step 7 and 8.
        # So `_add_civil_detail` is NOT called for 7 and 8?
        # Lines 437 in FILE content shows `_add_civil_detail` is defined but who calls it?
        # Ah, in the `if 'detalles' in data:` block from the OLD `generate_report` (lines 469-488 in Step 67)
        # BUT in the NEW `generate_report` (lines 61-265 in Step 146 replacement), I REMOVED the generic `if 'detalles' in data` block 
        # and replaced it with specific steps 1..15.
        
        # So:
        # Step 2 calls `_add_caudales_detail`. This method DOES have a hardcoded PageBreak and Title in lines 360-397. 
        # THIS IS THE BUG. It adds "3. Análisis..." and a PageBreak, which breaks the flow and numbering for Step 2.
        
        pass

    def _add_electromechanical_detail(self, story, electro_data):
        # Step 9 calls this?
        # Let's check Step 153 lines 220-229. It has inline logic for Step 9 "Diseño Electromecánico".
        # It does NOT call `_add_electromechanical_detail`.
        pass

    def _add_management_detail(self, story, gestion_data):
        # Step 10 & 11 use inline logic for Amb and Seg?
        # Lines 231-255 in Step 153 handle Env and Safety inline.
        # So this method is also unused.
        pass


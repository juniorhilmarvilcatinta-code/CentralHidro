"""
Exportador de Reportes - PDF y Excel
Similar a RETScreen para generar reportes profesionales
"""
import os
from datetime import datetime

class ExportadorReportes:
    def __init__(self, proyecto_data):
        self.proyecto = proyecto_data
    
    def exportar_pdf(self, filepath):
        """Exporta reporte completo a PDF"""
        try:
            from reportlab.lib.pagesizes import letter, A4
            from reportlab.lib import colors
            from reportlab.lib.units import inch
            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
            
            # Crear documento
            doc = SimpleDocTemplate(filepath, pagesize=A4)
            elements = []
            styles = getSampleStyleSheet()
            
            # Estilo personalizado para título
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#2c3e50'),
                spaceAfter=30,
                alignment=TA_CENTER
            )
            
            # Título
            elements.append(Paragraph("REPORTE TÉCNICO", title_style))
            elements.append(Paragraph("Central Hidroeléctrica", styles['Heading2']))
            elements.append(Spacer(1, 0.3*inch))
            
            # Información General
            info = self.proyecto.get('info_general', {})
            data_info = [
                ['INFORMACIÓN GENERAL', ''],
                ['Nombre del Proyecto:', info.get('nombre', 'N/A')],
                ['Ubicación:', info.get('ubicacion', 'N/A')],
                ['Responsable:', info.get('responsable', 'N/A')],
                ['Fecha:', datetime.now().strftime("%d/%m/%Y")]
            ]
            
            table_info = Table(data_info, colWidths=[3*inch, 4*inch])
            table_info.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            elements.append(table_info)
            elements.append(Spacer(1, 0.3*inch))
            
            # Parámetros Hidráulicos
            hidraulica = self.proyecto.get('hidraulica', {})
            data_hidraulica = [
                ['PARÁMETROS HIDRÁULICOS', 'Valor', 'Unidad'],
                ['Salto Bruto', f"{hidraulica.get('salto_bruto', 0):.2f}", 'm'],
                ['Salto Neto', f"{hidraulica.get('salto_neto', 0):.2f}", 'm'],
                ['Pérdidas Totales', f"{hidraulica.get('perdidas_totales', 0):.2f}", 'm'],
                ['Caudal de Diseño', f"{self.proyecto.get('caudales', {}).get('caudal_diseno', 0):.2f}", 'm³/s'],
                ['Potencia Hidráulica', f"{hidraulica.get('potencia_hidraulica', 0):.2f}", 'kW'],
                ['Potencia en Turbina', f"{hidraulica.get('potencia_turbina', 0):.2f}", 'kW'],
                ['Potencia Eléctrica', f"{hidraulica.get('potencia_electrica', 0):.2f}", 'kW']
            ]
            
            table_hidraulica = Table(data_hidraulica, colWidths=[3*inch, 2*inch, 1.5*inch])
            table_hidraulica.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2ecc71')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('ALIGN', (1, 1), (1, -1), 'RIGHT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.lightgreen),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            elements.append(table_hidraulica)
            elements.append(Spacer(1, 0.3*inch))
            
            # Turbina
            turbina = self.proyecto.get('turbina', {})
            data_turbina = [
                ['TURBINA SELECCIONADA', 'Especificación'],
                ['Tipo', turbina.get('tipo', 'N/A')],
                ['Número de Unidades', str(turbina.get('numero_unidades', 1))],
                ['Eficiencia', f"{turbina.get('eficiencia', 0)*100:.1f}%"],
                ['RPM', str(turbina.get('rpm', 0))],
                ['Velocidad Específica (Ns)', f"{turbina.get('ns', 0):.1f}"]
            ]
            
            table_turbina = Table(data_turbina, colWidths=[3*inch, 3.5*inch])
            table_turbina.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e67e22')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#fdebd0')),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            elements.append(table_turbina)
            elements.append(PageBreak())
            
            # Análisis Económico
            economico = self.proyecto.get('economico', {})
            data_economico = [
                ['ANÁLISIS ECONÓMICO', 'Valor'],
                ['Inversión Total', f"${economico.get('inversion_total', 0):,.2f} USD"],
                ['Costos O&M Anuales', f"${economico.get('costos_om', 0):,.2f} USD"],
                ['Precio de Energía', f"${economico.get('precio_energia', 0):.4f} USD/kWh"],
                ['Vida Útil', f"{economico.get('vida_util', 0)} años"],
                ['Tasa de Descuento', f"{economico.get('tasa_descuento', 0)*100:.1f}%"],
                ['', ''],
                ['VAN', f"${economico.get('van', 0):,.2f} USD"],
                ['TIR', f"{economico.get('tir', 0):.2f}%"],
                ['Periodo de Retorno', f"{economico.get('payback', 0):.1f} años"]
            ]
            
            table_economico = Table(data_economico, colWidths=[3.5*inch, 3*inch])
            table_economico.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#9b59b6')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('ALIGN', (1, 1), (1, -1), 'RIGHT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#e8daef')),
                ('BACKGROUND', (0, 7), (-1, -1), colors.HexColor('#d7bde2')),
                ('FONTNAME', (0, 7), (-1, -1), 'Helvetica-Bold'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            elements.append(table_economico)
            elements.append(Spacer(1, 0.3*inch))
            
            # Resultados
            resultados = self.proyecto.get('resultados', {})
            data_resultados = [
                ['PRODUCCIÓN Y EMISIONES', 'Valor'],
                ['Energía Anual', f"{resultados.get('energia_anual', 0):,.2f} MWh/año"],
                ['Factor de Planta', f"{resultados.get('factor_planta', 0):.1f}%"],
                ['Horas Equivalentes', f"{resultados.get('horas_equivalentes', 0):,.0f} h/año"],
                ['CO₂ Evitado', f"{resultados.get('co2_evitado', 0):,.2f} ton/año"]
            ]
            
            table_resultados = Table(data_resultados, colWidths=[3.5*inch, 3*inch])
            table_resultados.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#27ae60')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('ALIGN', (1, 1), (1, -1), 'RIGHT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#d5f4e6')),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            elements.append(table_resultados)
            
            # Pie de página
            elements.append(Spacer(1, 0.5*inch))
            footer_text = f"Generado por Sistema de Diseño de Centrales Hidroeléctricas v1.0 - {datetime.now().strftime('%d/%m/%Y %H:%M')}"
            elements.append(Paragraph(footer_text, styles['Normal']))
            
            # Construir PDF
            doc.build(elements)
            
            return True, "PDF generado exitosamente"
            
        except ImportError:
            return False, "Instalar reportlab: pip install reportlab"
        except Exception as e:
            return False, f"Error al generar PDF: {str(e)}"
    
    def exportar_html(self, filepath):
        """Exporta reporte a HTML profesional (sin dependencias externas)"""
        try:
            info = self.proyecto.get('proyecto', {})
            hidraulica = self.proyecto.get('hidraulica', {})
            turbina = self.proyecto.get('turbina', {})
            economico = self.proyecto.get('economico', {})
            resultados = self.proyecto.get('resultados', {})
            caudales = self.proyecto.get('caudales', {})
            
            html_content = f"""
            <!DOCTYPE html>
            <html lang="es">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Reporte Técnico - {info.get('nombre', 'Proyecto Hidroeléctrico')}</title>
                <style>
                    body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; max-width: 900px; margin: 0 auto; padding: 20px; background-color: #f9f9f9; }}
                    .container {{ background-color: white; padding: 40px; border-radius: 8px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); }}
                    header {{ text-align: center; margin-bottom: 40px; border-bottom: 3px solid #3498db; padding-bottom: 20px; }}
                    h1 {{ color: #2c3e50; margin: 0; font-size: 2.5em; }}
                    h2 {{ color: #3498db; border-left: 5px solid #3498db; padding-left: 15px; margin-top: 30px; }}
                    .subtitle {{ color: #7f8c8d; font-size: 1.2em; }}
                    table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
                    th, td {{ padding: 12px 15px; border-bottom: 1px solid #ddd; text-align: left; }}
                    th {{ background-color: #f2f2f2; color: #2c3e50; font-weight: bold; }}
                    tr:hover {{ background-color: #f5f5f5; }}
                    .highlight {{ color: #27ae60; font-weight: bold; }}
                    .metric-card {{ display: inline-block; width: 45%; background: #f8f9fa; padding: 15px; margin: 10px 1%; border-radius: 5px; border-left: 4px solid #3498db; box-sizing: border-box; }}
                    .metric-value {{ font-size: 1.5em; font-weight: bold; color: #2c3e50; display: block; }}
                    .metric-label {{ color: #7f8c8d; font-size: 0.9em; }}
                    footer {{ text-align: center; margin-top: 50px; color: #95a5a6; font-size: 0.8em; border-top: 1px solid #eee; padding-top: 20px; }}
                    @media print {{ body {{ background: white; }} .container {{ box-shadow: none; }} }}
                </style>
            </head>
            <body>
                <div class="container">
                    <header>
                        <h1>REPORTE TÉCNICO</h1>
                        <p class="subtitle">Central Hidroeléctrica: {info.get('nombre', 'Sin Nombre')}</p>
                        <p>Fecha de Generación: {datetime.now().strftime("%d/%m/%Y %H:%M")}</p>
                    </header>

                    <div class="section">
                        <h2>1. Información General</h2>
                        <table>
                            <tr><th>Parámetro</th><th>Detalle</th></tr>
                            <tr><td>Ubicación</td><td>{info.get('ubicacion', 'N/A')}</td></tr>
                            <tr><td>Responsable</td><td>{info.get('responsable', 'N/A')}</td></tr>
                        </table>
                    </div>

                    <div class="section">
                        <h2>2. Resumen Ejecutivo</h2>
                        <div class="metrics">
                            <div class="metric-card" style="border-left-color: #2ecc71;">
                                <span class="metric-value">{hidraulica.get('potencia_electrica', 0):,.2f} kW</span>
                                <span class="metric-label">Potencia Instalada</span>
                            </div>
                            <div class="metric-card" style="border-left-color: #f1c40f;">
                                <span class="metric-value">{resultados.get('energia_anual', 0):,.2f} MWh</span>
                                <span class="metric-label">Energía Anual Estimada</span>
                            </div>
                            <div class="metric-card" style="border-left-color: #e74c3c;">
                                <span class="metric-value">${economico.get('inversion_total', 0):,.2f}</span>
                                <span class="metric-label">Inversión Total</span>
                            </div>
                            <div class="metric-card" style="border-left-color: #9b59b6;">
                                <span class="metric-value">{economico.get('tir', 0):.2f}%</span>
                                <span class="metric-label">TIR (Tasa Interna de Retorno)</span>
                            </div>
                        </div>
                    </div>

                    <div class="section">
                        <h2>3. Parámetros Hidráulicos</h2>
                        <table>
                            <tr><th>Parámetro</th><th>Valor</th><th>Unidad</th></tr>
                            <tr><td>Salto Bruto</td><td>{hidraulica.get('salto_bruto', 0):.2f}</td><td>m</td></tr>
                            <tr><td>Salto Neto</td><td>{hidraulica.get('salto_neto', 0):.2f}</td><td>m</td></tr>
                            <tr><td>Caudal de Diseño</td><td>{caudales.get('caudal_diseno', 0):.2f}</td><td>m³/s</td></tr>
                            <tr><td>Pérdidas Totales</td><td>{hidraulica.get('perdidas_totales', 0):.2f}</td><td>m</td></tr>
                            <tr><td>Eficiencia Turbina</td><td>{hidraulica.get('eficiencia_turbina', 0)*100:.1f}</td><td>%</td></tr>
                        </table>
                    </div>

                    <div class="section">
                        <h2>4. Equipamiento Electromecánico</h2>
                        <table>
                            <tr><th>Componente</th><th>Especificación</th></tr>
                            <tr><td>Tipo de Turbina</td><td>{turbina.get('tipo', 'N/A')}</td></tr>
                            <tr><td>Número de Unidades</td><td>{turbina.get('numero_unidades', 1)}</td></tr>
                            <tr><td>RPM de Diseño</td><td>{turbina.get('rpm', 0)}</td></tr>
                            <tr><td>Velocidad Específica (Ns)</td><td>{turbina.get('ns', 0):.1f}</td></tr>
                        </table>
                    </div>

                    <div class="section">
                        <h2>5. Análisis Económico</h2>
                        <table>
                            <tr><th>Indicador</th><th>Valor</th></tr>
                            <tr><td>Precio de Energía</td><td>${economico.get('precio_energia', 0):.4f} USD/kWh</td></tr>
                            <tr><td>Ingresos Anuales</td><td>${resultados.get('ingreso_anual', 0):,.2f} USD</td></tr>
                            <tr><td>Costos O&M Anuales</td><td>${economico.get('costos_om', 0):,.2f} USD</td></tr>
                            <tr><td>Valor Actual Neto (VAN)</td><td class="highlight">${economico.get('van', 0):,.2f} USD</td></tr>
                            <tr><td>Periodo de Retorno</td><td>{economico.get('payback', 0):.1f} años</td></tr>
                        </table>
                    </div>
                    
                    <footer>
                        <p>Generado por Sistema de Diseño de Centrales Hidroeléctricas - {datetime.now().year}</p>
                    </footer>
                </div>
            </body>
            </html>
            """
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(html_content)
                
            return True, "Reporte HTML generado exitosamente"
            
        except Exception as e:
            return False, f"Error al generar HTML: {str(e)}"

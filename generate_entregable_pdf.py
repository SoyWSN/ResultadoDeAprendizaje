"""
generate_entregable_pdf.py
Generador del Documento PDF oficial de entrega de la práctica:
"Proyecto Orquestado con Docker"
Diseñado en 4 páginas exactas con balance tipográfico y visual profesional.
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas


class NumberedCanvas(canvas.Canvas):
    """Canvas para pie de página dinámico ('Página X de Y') y encabezado profesional."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#718096"))
        
        # Encabezado (a partir de la página 2)
        if self._pageNumber > 1:
            self.drawString(54, 755, "Desarrollo Web Integral | Práctica: Proyecto Orquestado con Docker")
            self.drawRightString(558, 755, "React + Django + MySQL")
            self.setStrokeColor(colors.HexColor("#CBD5E0"))
            self.setLineWidth(0.6)
            self.line(54, 748, 558, 748)
        
        # Pie de página (en todas las páginas)
        page_text = f"Página {self._pageNumber} de {page_count}"
        self.drawRightString(558, 34, page_text)
        self.drawString(54, 34, "Repositorio GitHub: https://github.com/SoyWSN/resultadoaprendizaje")
        self.setStrokeColor(colors.HexColor("#CBD5E0"))
        self.setLineWidth(0.6)
        self.line(54, 44, 558, 44)
        
        self.restoreState()


def build_pdf(filename: str):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    # Estilos tipográficos
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#1A365D'),
        alignment=1,
        spaceAfter=4
    )

    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor('#2B6CB0'),
        alignment=1,
        spaceAfter=10
    )

    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=colors.HexColor('#1A365D'),
        spaceBefore=6,
        spaceAfter=4,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12,
        textColor=colors.HexColor('#2B6CB0'),
        spaceBefore=4,
        spaceAfter=2,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#2D3748'),
        spaceAfter=4
    )

    body_bold = ParagraphStyle(
        'CustomBodyBold',
        parent=body_style,
        fontName='Helvetica-Bold'
    )

    callout_style = ParagraphStyle(
        'CalloutText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#1A365D')
    )

    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        textColor=colors.white,
        alignment=1
    )

    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.8,
        leading=10,
        textColor=colors.HexColor('#2D3748')
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=table_cell,
        fontName='Helvetica-Bold',
        textColor=colors.HexColor('#1A365D')
    )

    base_screenshots = r"C:\Users\oskar\Desktop\Code\DesarrolloWebIntegarl\ResultadoDeAprendizaje\docs\screenshots"
    img1_path = os.path.join(base_screenshots, "captura1_docker_ps.png")
    img2_path = os.path.join(base_screenshots, "captura2_frontend.png")
    img3_path = os.path.join(base_screenshots, "captura3_backend_swagger.png")
    img4_path = os.path.join(base_screenshots, "captura4_persistencia.png")

    story = []

    # =========================================================================
    # PÁGINA 1: PORTADA, DATOS, REPOSITORIO Y ARQUITECTURA
    # =========================================================================
    story.append(Paragraph("PROYECTO ORQUESTADO CON DOCKER", title_style))
    story.append(Paragraph("Empaquetamiento y Despliegue Multi-Contenedor: React + Django + MySQL", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#2B6CB0'), spaceBefore=0, spaceAfter=8))

    # Metadatos del Estudiante
    info_data = [
        [
            Paragraph("<b>Materia:</b> Desarrollo Web Integral", table_cell),
            Paragraph("<b>Práctica:</b> Orquestación Docker Unidad 3", table_cell)
        ],
        [
            Paragraph("<b>Alumno:</b> Oskar", table_cell),
            Paragraph("<b>Fecha:</b> Noviembre 2026", table_cell)
        ],
        [
            Paragraph("<b>Repositorio GitHub:</b> <font color='#2B6CB0'><u>https://github.com/SoyWSN/resultadoaprendizaje</u></font>", table_cell),
            Paragraph("<b>Estado de Contenedores:</b> 3 Servicios Orquestados (Up)", table_cell)
        ]
    ]
    info_table = Table(info_data, colWidths=[270, 234])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F7FAFC')),
        ('BOX', (0, 0), (-1, -1), 0.8, colors.HexColor('#CBD5E0')),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 8))

    # Apartado 1: Repositorio
    story.append(Paragraph("1. Enlace al Repositorio de GitHub y Estructura de Archivos", h1_style))
    story.append(Paragraph(
        "El proyecto se encuentra versionado en GitHub con la infraestructura completa de contenedores para despliegue automatizado con el comando <code>docker compose up --build</code>.",
        body_style
    ))

    repo_files_data = [
        [Paragraph("Archivo / Componente", table_header), Paragraph("Ubicación", table_header), Paragraph("Propósito y Configuración Clave", table_header)],
        [
            Paragraph("<code>docker-compose.yml</code>", table_cell_bold),
            Paragraph("Raíz", table_cell),
            Paragraph("Director de orquesta. Declara los 3 servicios (<code>db</code>, <code>backend</code>, <code>frontend</code>), la red interna privada <code>clinica_red_interna</code> y el volumen persistente <code>clinica_datos_mysql</code>.", table_cell)
        ],
        [
            Paragraph("<code>Dockerfile</code> (Frontend)", table_cell_bold),
            Paragraph("<code>frontend/</code>", table_cell),
            Paragraph("Imagen Node.js 20. Configura arranque escuchando en todas las interfaces (<code>0.0.0.0:5173</code>) para permitir el acceso desde el navegador del host.", table_cell)
        ],
        [
            Paragraph("<code>Dockerfile</code> (Backend)", table_cell_bold),
            Paragraph("<code>backend/</code>", table_cell),
            Paragraph("Imagen Python 3.11. Instala herramientas nativas Linux para MySQL (<code>default-libmysqlclient-dev</code>, <code>pkg-config</code>, <code>gcc</code>) y ejecuta script de arranque con migraciones.", table_cell)
        ],
        [
            Paragraph("<code>.dockerignore</code>", table_cell_bold),
            Paragraph("Raíz, front y back", table_cell),
            Paragraph("Excluye <code>node_modules</code>, <code>venv</code>, <code>__pycache__</code>, archivos <code>.env</code> y caches para imágenes limpias, seguras y ligeras.", table_cell)
        ],
        [
            Paragraph("<code>.env</code> / <code>.env.example</code>", table_cell_bold),
            Paragraph("Raíz", table_cell),
            Paragraph("Variables de entorno para credenciales de MySQL y clave secreta de Django, manteniendo la seguridad sin hardcodearlas en git.", table_cell)
        ],
        [
            Paragraph("<code>README.md</code>", table_cell_bold),
            Paragraph("Raíz", table_cell),
            Paragraph("Instrucciones claras de instalación con un solo comando, guía de endpoints y pasos de prueba de persistencia.", table_cell)
        ],
    ]
    repo_table = Table(repo_files_data, colWidths=[120, 95, 289])
    repo_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1A365D')),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E0')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F7FAFC')]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(repo_table)
    story.append(Spacer(1, 8))

    # Apartado 1.2: Arquitectura del Sistema
    story.append(Paragraph("Arquitectura del Sistema Multi-Contenedor", h2_style))
    story.append(Paragraph(
        "• <b>Servicio de Base de Datos (<code>clinica_db</code>):</b> Motor MySQL 8.0 oficial con <i>healthcheck</i> de verificación (<code>mysqladmin ping</code>) y volumen nombrado <code>clinica_datos_mysql</code> montado en <code>/var/lib/mysql</code>.<br/>"
        "• <b>Servicio de Backend (<code>clinica_backend</code>):</b> API REST en Django con SimpleJWT y Swagger UI. Posee dependencia saludable sobre la BD (<code>condition: service_healthy</code>) y expone el puerto <code>8000</code>.<br/>"
        "• <b>Servicio de Frontend (<code>clinica_frontend</code>):</b> Aplicación SPA React (Vite) con Semantic UI, dependiente del backend y expuesta en el puerto <code>5173</code>.<br/>"
        "• <b>Red Interna (<code>clinica_red_interna</code>):</b> Red bridge aislada que permite resolución DNS interna por nombre de servicio (<code>db</code>, <code>backend</code>).",
        body_style
    ))

    story.append(PageBreak())

    # =========================================================================
    # PÁGINA 2: CAPTURA 1 (DOCKER PS) Y CAPTURA 2 (FRONTEND REACT)
    # =========================================================================
    story.append(Paragraph("2. Captura 1: Contenedores en Ejecución (<code>docker ps</code>)", h1_style))
    story.append(Paragraph(
        "Ejecución del comando <code>docker ps</code> en PowerShell. Se confirma que los tres contenedores (<code>clinica_frontend</code>, <code>clinica_backend</code> y <code>clinica_db</code>) se encuentran en estado <b>Up</b>, comunicados mediante la red interna y con sus puertos expuestos correctamente:",
        body_style
    ))
    if os.path.exists(img1_path):
        img1 = Image(img1_path, width=490, height=160)
        story.append(img1)
        story.append(Spacer(1, 10))

    story.append(Paragraph("3. Captura 2: El Frontend en el Navegador (<code>http://localhost:5173</code>)", h1_style))
    story.append(Paragraph(
        "Aplicación Frontend en <b>React + Vite</b> corriendo dentro del contenedor y visualizada desde el navegador del sistema anfitrión. Tal como exige el Paso 1 de la práctica, el servidor Vite escucha en <code>0.0.0.0:5173</code>, permitiendo el renderizado completo de la interfaz sin pantallas en blanco:",
        body_style
    ))
    if os.path.exists(img2_path):
        img2 = Image(img2_path, width=490, height=215)
        story.append(img2)

    story.append(PageBreak())

    # =========================================================================
    # PÁGINA 3: CAPTURA 3 (BACKEND SWAGGER) Y CAPTURA 4 (PERSISTENCIA)
    # =========================================================================
    story.append(Paragraph("4. Captura 3: El Backend en el Navegador (Swagger API en <code>http://localhost:8000</code>)", h1_style))
    story.append(Paragraph(
        "Documentación interactiva de la API de Django servida a través de <b>Swagger UI (drf-yasg)</b> en el puerto <code>8000</code>. El backend cuenta con <code>ALLOWED_HOSTS = ['*']</code> y configuración CORS abierta para la comunicación con React:",
        body_style
    ))
    if os.path.exists(img3_path):
        img3 = Image(img3_path, width=490, height=210)
        story.append(img3)
        story.append(Spacer(1, 8))

    story.append(Paragraph("5. Captura 4: Prueba de Fuego (Persistencia de Datos en MySQL)", h1_style))
    story.append(Paragraph(
        "Demostración de persistencia: se registró un usuario en la BD, se apagaron por completo los contenedores con <code>docker compose down</code> (removiendo contenedores y red) y se volvieron a levantar con <code>docker compose up -d</code>. El usuario sigue registrado gracias al volumen nombrado:",
        body_style
    ))
    if os.path.exists(img4_path):
        img4 = Image(img4_path, width=490, height=210)
        story.append(img4)

    story.append(PageBreak())

    # =========================================================================
    # PÁGINA 4: CONCLUSIÓN TÉCNICA Y SÍNTESIS
    # =========================================================================
    story.append(Paragraph("6. Conclusión", h1_style))
    story.append(Paragraph(
        "<b>Pregunta de reflexión:</b> <i>¿Qué ventaja tiene usar Docker para levantar un proyecto full stack en lugar de tener que instalar y configurar Python, Node y MySQL por separado en cada computadora?</i>",
        h2_style
    ))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#2B6CB0'), spaceBefore=2, spaceAfter=8))

    conclusion_points = [
        ("1. Eliminación del dilema 'En mi máquina sí funciona' (Paridad de entornos)",
         "Cada miembro del equipo de desarrollo, docente o evaluador ejecuta exactamente las mismas versiones de Python (3.11), Node.js (20) y motor MySQL (8.0). Se eliminan discrepancias causadas por versiones dispares de librerías globales o diferencias entre Windows, macOS y distribuciones Linux."),
        
        ("2. Encapsulamiento de librerías nativas del sistema operativo",
         "Conectar Python con MySQL exige herramientas del sistema operativo compiladas en C/C++ (<code>default-libmysqlclient-dev</code>, <code>pkg-config</code>, <code>gcc</code>). En una instalación manual tradicional, esto suele detonar errores complejos de compilación en el anfitrión. Docker encapsula estas dependencias en la imagen sin requerir alterar la máquina del desarrollador."),
        
        ("3. Despliegue automatizado con un solo comando (Zero Configuration)",
         "Sin Docker, levantar este proyecto obligaría a instalar Python, crear entornos virtuales, instalar pip dependencies, instalar Node, ejecutar npm install, descargar e instalar el servicio MySQL, crear esquemas, usuarios, contraseñas y permisos manuales. Con Docker Compose, un solo comando (<code>docker compose up --build</code>) descarga, construye, migra y arranca todo en minutos."),
        
        ("4. Red interna privada y aislamiento de servicios",
         "Los contenedores se comunican internamente mediante nombres de host DNS definidos (<code>db</code>, <code>backend</code>) sobre una red privada puente. Esto previene colisiones de puertos con otros servicios locales que ya ocupen el puerto 3306 o 8000 en el anfitrión, incrementando la seguridad y el orden."),
        
        ("5. Persistencia desacoplada del ciclo de vida del contenedor",
         "Mediante volúmenes nombrados de Docker (<code>clinica_datos_mysql</code>), los datos de la base de datos se almacenan en el sistema host de manera independiente. Esto permite detener, recrear o actualizar contenedores e imágenes sin riesgo alguno de pérdida de información.")
    ]

    for title, text in conclusion_points:
        story.append(Paragraph(f"• <b>{title}:</b>", body_bold))
        story.append(Paragraph(text, body_style))
        story.append(Spacer(1, 2))

    story.append(Spacer(1, 6))
    callout_box = [
        [Paragraph(
            "<b>Síntesis Final:</b> La adopción de Docker y Docker Compose en proyectos Full Stack resuelve la complejidad operativa del despliegue moderno. Convierte la configuración de infraestructura en código reproducible (<i>Infrastructure as Code</i>), garantizando que la entrega de software sea ágil, confiable y con calidad profesional.",
            callout_style
        )]
    ]
    callout_table = Table(callout_box, colWidths=[504])
    callout_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#EBF8FF')),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#3182CE')),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
    ]))
    story.append(callout_table)

    # Construir documento PDF con NumberedCanvas
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF generado con éxito en: {filename}")


if __name__ == '__main__':
    target_path = r"C:\Users\oskar\Desktop\Code\DesarrolloWebIntegarl\ResultadoDeAprendizaje\Proyecto_Orquestado_Docker_Entregable.pdf"
    build_pdf(target_path)

from textwrap import wrap
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib import colors

pdf_path = "./Tulio_Bastidas_CV_QA3.pdf"

doc = SimpleDocTemplate(pdf_path)
styles = getSampleStyleSheet()
story = []

def add_heading(text):
    story.append(Paragraph(f"<b>{text}</b>", styles['Heading2']))
    story.append(Spacer(0.5, 0.2*cm))

# Header
story.append(Paragraph("<b>Tulio Bastidas</b>", styles['Title']))
story.append(Paragraph("QA Analyst | QA Tester | Manual & Automation Testing | SQL | Selenium | Python", styles['BodyText']))
story.append(Paragraph("Buenos Aires, Argentina | +54 911-2790-0185 | tuliobast.trabajo@gmail.com", styles['BodyText']))
story.append(Paragraph("LinkedIn: linkedin.com/in/tulio-bastidas | GitHub: github.com/tuliobast", styles['BodyText']))
story.append(Spacer(1, 0.4*cm))

# Summary
add_heading("Perfil Profesional")
summary = ("QA Analyst con experiencia en testing manual y automatizado, diseño y ejecución "
           "de casos de prueba, validación de APIs mediante Postman y análisis de datos "
           "utilizando SQL. Especializado en entornos críticos donde la calidad, trazabilidad"
           "y detección temprana de defectos son esenciales. Experiencia colaborando con equipos "
           "agiles y automatizando validaciones con Selenium, Pytest y Python.")
story.append(Paragraph(summary, styles['BodyText']))

# Skills
add_heading("Competencias Claves")
skills = [
    "Pruebas Funcionales, Pruebas de Regresión, Diseño de Casos de Prueba",
    "Testeo de APIs (Postman), reporte y trazabilidad de incidencias",
    "Selenium, Pytest, Page Object Model (POM)",
    "Linux, Python, SQL, JavaScript, HTML/CSS", 
    "Jira, Git/GitHub, Scrum"
]
story.append(ListFlowable([ListItem(Paragraph(s, styles['BodyText'])) for s in skills], bulletType='bullet'))

# Experience
add_heading("Experiencia Profesional")
exp1 = [
    "Diseñé y ejecuté casos de prueba funcionales y de regresión.",
    "Reporté y gestioné bugs facilitando su reproducción y resolución.",
    "Implementé pruebas automatizadas con Selenium y Pytest, reduciendo en un 35% los tiempos de validación de regresión.",
    "Validé datos y realicé troubleshooting mediante SQL.",
    "Ejecuté testing de APIs REST con Postman."
]
story.append(Paragraph("<b>Freelancer (03/2023 – 11/2025)</b> – Analista QA", styles['BodyText']))
story.append(ListFlowable([ListItem(Paragraph(e, styles['BodyText'])) for e in exp1], bulletType='bullet'))

exp2 = [
    "Analicé grandes volúmenes de datos mediante SQL.",
    "Automaticé la extracción de KPIs y reportes con Python.",
    "Supervisé pruebas piloto y de campo documentando fallas.",
    "Detecté y analicé fallas e interferencias en sistemas complejos.",
    "Ejecuté validaciones técnicas en puestas en producción."
]
story.append(Paragraph("<b>Movilnet (08/2010 – 08/2018)</b> – Especialista en Optimización de Radiofrecuencia | Testing Técnico y Validación Operativa", styles['BodyText']))
story.append(ListFlowable([ListItem(Paragraph(e, styles['BodyText'])) for e in exp2], bulletType='bullet'))


exp3 = [
    "Evalué parámetros de calidad de servicio (QoS) para proyectos de telecomunicaciones.",
    "Planifiqué y realicé pruebas de campo (Drive Test) para la detección y diagnóstico de fallas de servicio.",
    "Elaboré informes técnicos detallados para la toma de decisiones estratégicas.",
    "Realicé análisis técnico y soporte a proyectos de radiodifusión y telecomunicaciones.",
]
story.append(Paragraph("<b>Conatel (07/2008 – 07/2010)</b> – Ingeniero de Radiofrecuencia", styles['BodyText']))
story.append(ListFlowable([ListItem(Paragraph(e, styles['BodyText'])) for e in exp3], bulletType='bullet'))

# Education
add_heading("Formación Académica y Complementaria")
edu = [
    "Front-end React – Oracle Next Education (2024–2025)",
    "Data Analyst / Big Data & Full Stack Python – Codo a Codo 4.0 (2023)",
    "Diplomatura en Business Intelligence – Universidad Tecnológica Nacional (2022)",
    "Ingeniero de Telecomunicaciones – UNEFA (2004–2008)",
]
story.append(ListFlowable([ListItem(Paragraph(e, styles['BodyText'])) for e in edu], bulletType='bullet'))

add_heading("Idiomas")
story.append(Paragraph("Español: Nativo | Inglés: Intermedio (B2)", styles['BodyText']))

doc.build(story)

print(pdf_path)

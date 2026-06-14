from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

arquivo = "../relatorios/relatorio.pdf"

pdf = SimpleDocTemplate(arquivo)

texto = """
Relatório de Acidentes
Sistema ETL + Machine Learning
Modelo utilizado: KNN
"""

elementos = []
elementos.append(

Paragraph(
texto,
getSampleStyleSheet()["Normal"]
)

)

pdf.build(elementos)

print("PDF criado!")
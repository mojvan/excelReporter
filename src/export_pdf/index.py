from reportlab.pdfgen import canvas
from src.export_pdf.chart import create_chart
from src.export_pdf.create_pdf import create_pdf



def make_pdf(result):

    # -----------------------------
    # ساخت نمودار
    # -----------------------------
    create_chart(result)

    # -----------------------------
    # ساخت PDF
    # -----------------------------
    pdf = canvas.Canvas(
        "reports/report.pdf"
    )



    create_pdf(result)
    



    print("PDF created")
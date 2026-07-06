from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import arabic_reshaper
from bidi.algorithm import get_display
from reportlab.lib.utils import ImageReader

def farsi(text):
    """متن فارسی را برای نمایش صحیح در PDF آماده می‌کند"""
    reshaped_text = arabic_reshaper.reshape(text)
    bidi_text = get_display(reshaped_text)
    return bidi_text


def create_pdf(result):


  # ثبت فونت
    pdfmetrics.registerFont(
    TTFont(
        "Titr",
        "fonts/BTitrBd.ttf"
    )
    )

    pdfmetrics.registerFont(
    TTFont(
        "Yekan",
        "fonts/BYekan.ttf"
    )
    )
  
    # -----------------------------
    # ساخت PDF
    # -----------------------------
    pdf = canvas.Canvas(
        "reports/report.pdf"
    )

    pdf.setFont(
        "Titr",
        18
    )


    pdf.drawRightString(
        300,
        800,
        farsi("گزارش فروش")
    )

    pdf.setFont(
        "Yekan",
        16
    )


    pdf.drawRightString(
        550,
        760,
        farsi(f"مجموع فروش: {result['total']:,.0f}")
    )

    pdf.drawRightString(
        550,
        740,
        farsi(f"میانگین فروش: {result['avg']:,.0f}")
    )

    pdf.drawRightString(
        550,
        720,
        farsi(f"محصول برتر: {result['top']}")
    )

        # -----------------------------
    # درج نمودار
    # -----------------------------
    chart = ImageReader(
        "reports/chart.png"
    )

    pdf.drawImage(
        chart,
        50,
        380,
        width=500,
        height=300
    )


    pdf.save()

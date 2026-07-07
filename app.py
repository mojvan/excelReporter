import base64

import streamlit as st

from src.load_data import load
from src.clean_data import clean
from src.analyze import create_report
from src.export_excel import export
from src.export_pdf.index import make_pdf
from src.validation import validate,ValidationError

# =====================================================
# تنظیمات صفحه
# =====================================================
st.set_page_config(
    page_title="Excel Report Builder",
    layout="wide"
)
# =====================================================
# تابع بارگذاری فونت و تبدیل آن به Base64
# =====================================================
def load_font(path):
    with open(path, "rb") as file:
        return base64.b64encode(
            file.read()
        ).decode()


# =====================================================
# بارگذاری فونت‌های فارسی
# =====================================================
yekan_font = load_font(
    "fonts/BYekan.ttf"
)

titr_font = load_font(
    "fonts/BTitrBd.ttf"
)


# =====================================================
# اعمال فونت‌های فارسی
# =====================================================
st.markdown(
    f"""
<style>

@font-face {{
    font-family: 'BYekan';
    src: url(data:font/ttf;base64,{yekan_font});
}}

@font-face {{
    font-family: 'BTitr';
    src: url(data:font/ttf;base64,{titr_font});
}}

html,
body,
p,
div,
span,
label {{
    font-family: 'BYekan';
}}

h1 {{
    font-family: 'BTitr';
}}

</style>
""",
    unsafe_allow_html=True
)


# =====================================================
# تنظیم استایل کلی صفحه
# =====================================================
st.markdown(
    """
<style>

html,
body,
[class*="css"] {

    direction: rtl;
    text-align: right;

}

.stMetric {

    text-align: center;

}

.stButton > button,
.stDownloadButton > button {

    width: 100%;
    border-radius: 12px;

}

h1,
h2,
h3 {

    text-align: center;

}

</style>
""",
    unsafe_allow_html=True
)





# =====================================================
# عنوان برنامه
# =====================================================
st.markdown(
    """
<h1>
📊 سیستم گزارش‌ساز هوشمند اکسل
</h1>
""",
    unsafe_allow_html=True
)

st.caption(
    "آپلود فایل → تحلیل → خروجی PDF و Excel"
)


# =====================================================
# دریافت فایل اکسل
# =====================================================
uploaded = st.file_uploader(
    "فایل اکسل را انتخاب کنید",
    type=["xlsx"]
)


# =====================================================
# پردازش فایل پس از آپلود
# =====================================================
if uploaded:

    input_path = "uploads/input.xlsx"

    try:

        # ذخیره فایل
        with open(
            input_path,
            "wb"
        ) as file:

            file.write(
                uploaded.read()
            )

        with st.spinner("در حال پردازش..."):

            df = load(input_path)

            validate(df)

            df = clean(df)

            report = create_report(df)

            export(report)

            make_pdf(report)

        st.success("گزارش آماده شد.")

    except ValidationError as e:

        st.error(str(e))
        st.stop()

    except Exception as e:
    # نمایش خطا در Streamlit
        st.error(f"خطایی  رخ داد:\n\n{str(e)}")
        print(e)
    
    # نمایش جزئیات کامل در کنسول
        import traceback
        print("=" * 50)
        print("ERROR DETAILS:")
        traceback.print_exc()
        print("=" * 50)
    
        st.stop()

    # =================================================
    # نمایش شاخص‌های کلیدی (KPI)
    # =================================================
    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "فروش کل",
            f"{report['total']:,.0f}"
        )

    with col2:

        st.metric(
            "میانگین فروش",
            f"{report['avg']:,.0f}"
        )

    with col3:

        st.metric(
            "محصول برتر",
            report["top"]
        )


    # =================================================
    # نمایش نمودار فروش شهرها
    # =================================================
    st.subheader(
        "فروش شهرها"
    )

    st.bar_chart(
        report["city"]
    )


    # =================================================
    # دکمه دانلود فایل اکسل
    # =================================================
    with open(
        "reports/report.xlsx",
        "rb"
    ) as file:

        st.download_button(
            "⬇ دانلود Excel",
            file,
            file_name="report.xlsx"
        )


    # =================================================
    # دکمه دانلود فایل PDF
    # =================================================
    with open(
        "reports/report.pdf",
        "rb"
    ) as file:

        st.download_button(
            "⬇ دانلود PDF",
            file,
            file_name="report.pdf"
        )
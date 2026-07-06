
import pandas as pd


#  این تابع ورودی را از تابع  قبلی می گیرد و وظیفه ساخت فایل گزارش اکسل را بر عهده دارد
def export(result):

    # یک فایل اکسل جدید با قابلیت ساخت نمودار و قالب بندی در آدرس مذکور ایجاد می‌کنیم.
    writer = pd.ExcelWriter(
        "reports/report.xlsx",
        engine="xlsxwriter"
    )

    # داده‌هایی که قرار است داخل فایل اکسل نوشته شوند را به یک دیتافریم تبدیل می‌کنیم.
    data = pd.DataFrame({
        "شاخص": [
            "فروش کل",
            "میانگین",
            "محصول برتر"
        ],
        "مقدار": [
            result["total"],
            result["avg"],
            result["top"]
        ]
    })

    # دیتافریم را داخل شیت داشبورد ذخیره می‌کنیم و باعث می‌شود شماره ردیف‌ها داخل فایل اکسل نوشته نشود.
    data.to_excel(
        writer,
        sheet_name="dashboard",
        index=False
    )

    # شیء وورکبوک را از فایل اکسل دریافت می‌کنیم
    # تا بتوانیم امکانات پیشرفته مثل نمودار ایجاد کنیم.
    workbook = writer.book

    # شیت داشبورد را دریافت می‌کنیم تا بتوانیم روی آن عملیات انجام دهیم.
    worksheet = writer.sheets["dashboard"]

    # یک نمودار ستونی ایجاد می‌کنیم.
    chart = workbook.add_chart({
        "type": "column"
    })

    # داده‌های نمودار را مشخص می‌کنیم.
    chart.add_series({

        # عنوان نمودار
        "name": "گزارش فروش",

        # ستون شاخص‌ها (فروش کل، میانگین)
        "categories": [
            "dashboard",
            1,
            0,
            2,
            0
        ],

        # ستون مقادیر عددی
        "values": [
            "dashboard",
            1,
            1,
            2,
            1
        ]
    })

    # نمودار را از سلول D3 داخل شیت قرار می‌دهیم.
    worksheet.insert_chart(
        "D3",
        chart
    )

    # فایل اکسل را ذخیره و می‌بندیم.
    writer.close()
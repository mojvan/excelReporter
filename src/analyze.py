def create_report(df):

    total = df["مبلغ"].sum()

    avg = df["مبلغ"].mean()

    city = df.groupby("شهر")["مبلغ"].sum()

    top = df.groupby("محصول")["مبلغ"].sum().idxmax()

    return {
        "total": total,
        "avg": avg,
        "city": city,
        "top":top

    }
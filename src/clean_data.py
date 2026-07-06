def clean(df):
    df=df.dropna()
    df=df.drop_duplicates()

    df["مبلغ"]=(
        df["تعداد"]*
        df["قیمت"]
    )

    return df
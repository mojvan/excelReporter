import pandas as pd


class ValidationError(Exception):
    pass


def validate(df: pd.DataFrame):

    if df.empty:
        raise ValidationError(
            "فایل اکسل خالی است."
        )

    for value in df["تعداد"]:

        if type(value) != int:
            raise ValidationError(
                "ستون «تعداد» باید فقط شامل عدد باشد."
            )
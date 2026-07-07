FROM python:3.14.6

WORKDIR /app

# غیرفعال کردن telemetry
ENV STREAMLIT_TELEMETRY_ENABLED=false
ENV STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

COPY . .

RUN pip install --upgrade pip -i https://mirror2.chabokan.net/pypi/simple/

RUN pip install --no-cache-dir -r requirements.txt \
    -i https://mirror2.chabokan.net/pypi/simple/

ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
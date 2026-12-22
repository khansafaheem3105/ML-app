FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
ENV STREAMLIT_THEME_BASE=light STREAMLIT_THEME_PRIMARY_COLOR=#e75480
EXPOSE 80
CMD ["streamlit","run","app.py","--server.port=80","--server.address=0.0.0.0"]

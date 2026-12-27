FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Without root. The volume on /app/output has to belong to uid 1000 on the host too.
RUN useradd --uid 1000 --create-home app \
    && mkdir -p /app/output && chown app:app /app/output && chmod +x /app/entrypoint.sh
USER app

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=5s --start-period=180s --retries=5 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/')" || exit 1

CMD ["sh", "/app/entrypoint.sh"]

FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirments.txt
COPY . .
EXPOSE 5000
CMD ["python", "main.py"]

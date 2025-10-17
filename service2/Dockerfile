FROM python:3.13.1

WORKDIR /service2


COPY reqs.txt .
RUN pip install --no-cache-dir -r reqs.txt


COPY . .

CMD ["python", "main.py"]
FROM python:3.13.1

WORKDIR /service1

COPY reqs.txt .
RUN pip install --no-cache-dir -r reqs.txt


COPY . .

CMD ["python", "main.py"]
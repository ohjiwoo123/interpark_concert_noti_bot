FROM python:3.9

WORKDIR /bugreport

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "notice_concert.py"]

FROM python:3.10.10

RUN mkdir -p /address

WORKDIR /address

COPY requirements.txt .

RUN pip3 install --upgrade pip

RUN pip3 install --no-cache-dir -r requirements.txt

COPY . /address

ENTRYPOINT ["python3", "./app/api.py"]
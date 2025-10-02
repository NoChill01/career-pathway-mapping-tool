FROM python:3.10


WORKDIR /app


COPY ./requirements_docker.txt /app/requirements.txt

RUN pip install -r /app/requirements.txt


COPY ./app /app/

EXPOSE 3001



CMD ["python", "/app/core/main.py"]



FROM docker.io/pytorch/pytorch:2.9.0-cuda12.8-cudnn9-runtime

ADD requirements.txt requirements.txt
RUN pip install -r requirements.txt --upgrade

ADD main.py main.py

CMD [ "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080" ]
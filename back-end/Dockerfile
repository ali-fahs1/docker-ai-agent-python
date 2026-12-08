FROM python:3.13.4-slim-bullseye


RUN python -m venv /opt/venv/
ENV PATH=/opt/venv/bin:$PATH   


WORKDIR /app
# docker build -f Dockerfile -t alifahs17/ai_agent:lastest .
COPY requirements.txt /tmp/requirements.txt


RUN pip install -r /tmp/requirements.txt


COPY ./src .
CMD [ "python","-m","http.server","8000" ]
# FROM python:3.13.4-slim-bullseye
FROM python:3.13.4-slim-bookworm


# RUN apt-get update && apt-get install -y curl 
RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*


RUN python -m venv /opt/venv/
ENV PATH=/opt/venv/bin:$PATH   


WORKDIR /app
# docker build -f Dockerfile -t alifahs17/ai_agent:lastest .
COPY requirements.txt /tmp/requirements.txt


RUN pip install -r /tmp/requirements.txt


COPY ./src .
CMD [ "python","-m","http.server","8000" ]
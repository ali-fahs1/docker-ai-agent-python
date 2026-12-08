FROM python:3.13.4-slim-bullseye

WORKDIR /app
# docker build -f Dockerfile -t alifahs17/ai_agent:lastest .

COPY ./src .
CMD [ "python","-m","http.server","8000" ]
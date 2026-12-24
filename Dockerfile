FROM ubuntu:24.04

RUN apt-get update && apt-get install -y --no-install-recommends \
    fortune-mod fortunes-min cowsay socat ca-certificates \
    && rm -rf /var/lib/apt/lists/*

ENV PATH="/usr/games:${PATH}"

WORKDIR /app

COPY wisecow.sh .
COPY handle_request.sh .

RUN chmod +x wisecow.sh handle_request.sh

EXPOSE 4499

CMD ["bash", "./wisecow.sh"]

FROM ubuntu:20.04

# Evita prompts interativos
ENV DEBIAN_FRONTEND=noninteractive

# Instala Python, Pip e Git em uma única camada
RUN apt-get update && \
    apt-get install -y python3.9 python3-pip git && \
    rm -rf /var/lib/apt/lists/*

# Define o diretório de trabalho (onde você cairá ao entrar no container)
# WORKDIR /Meuapp

# Comando padrão
CMD ["/bin/bash"]
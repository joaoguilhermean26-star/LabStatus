# Usa uma imagem oficial e enxuta do Python como base.

FROM python:3.13-slim

# Define /app como diretório de trabalho dentro da imagem.
WORKDIR /app

# Copia primeiro o arquivo que contém as dependências.
COPY requirements.txt .

# Instala as dependências Python dentro da imagem.
RUN python -m pip install --no-cache-dir -r requirements.txt

# Copia os demais arquivos do projeto para a imagem.
COPY . .

# Documenta que nossa aplicação utiliza a porta 5000.
# Atenção: EXPOSE não publica essa porta no computador.
EXPOSE 5000

# Define o comando executado quando o container iniciar.
CMD ["python", "app.py"]
## Parent image
FROM python:3.10-slim # lightweight and reduces image size, makes deployments faster

## Essential environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 # makes python output logs immediately

## Work directory inside the docker container
WORKDIR /app

## Installing system dependancies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/* # removes cached package files after installation. Reduces docker image size

## Copying ur all contents from local to app
COPY . .

## Run setup.py
RUN pip install --no-cache-dir -e .
'''
This installs your python project in the container

.e This means “editable install” of the current project.
It uses your setup.py.
Since your project has a setup.py, this tells Python: Install this project as a package.

'''

# Used PORTS
EXPOSE 8501 # Streamlit
EXPOSE 9999 # FastAPI

# Run the app 
CMD ["python", "app/main.py"]

'''
This Dockerfile containerizes your whole Sports Travel Agent application. 
It builds a Docker image containing your FastAPI backend, Streamlit frontend, LangGraph agent, tools, dependencies, and startup script


What does pip install -e . do?
It installs the project as an editable Python package using setup.py. 
This allows internal imports like from app.core.graph import * to work correctly inside the container

'''
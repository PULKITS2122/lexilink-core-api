# Use an official, lightweight Python runtime base image
FROM python:3.13-slim

# Set the working folder inside the container
WORKDIR /code

# Copy the requirements file first to optimize installation caching
COPY ./requirements.txt /code/requirements.txt

# Update the core system packages to fix vulnerabilities, then install Python requirements
RUN apt-get update && apt-get upgrade -y && \
    pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copy all your local project code and data folder into the container
COPY ./main.py /code/main.py
COPY ./chroma_storage /code/chroma_storage

# Expose port 8000 so we can access the web server
EXPOSE 8000

# Run the Uvicorn web server engine inside the container on port 8000
CMD ["python3", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
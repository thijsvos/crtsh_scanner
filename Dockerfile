# Use the official lightweight Python image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file and install dependencies first to leverage caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application package and the main script
COPY crtsh/ ./crtsh/
COPY main.py .

# Set the entrypoint to run the script
ENTRYPOINT ["python", "main.py"]
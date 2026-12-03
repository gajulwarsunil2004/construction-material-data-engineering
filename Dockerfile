
# Use Python 3.14 as the base image
FROM python:3.14-slim

# Set the working directory inside the container
WORKDIR /app

# Copy Python dependencies
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files into the container
COPY . .

# Run the complete data pipeline
CMD ["python", "run_pipeline.py"]

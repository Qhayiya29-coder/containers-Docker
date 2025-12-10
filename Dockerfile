# Use Python 3.11 slim image as base
FROM python:3.11-slim

# Set working directory in the container
WORKDIR /app

# Copy the calculator application to the container
COPY calculator.py .

# Make the script executable
RUN chmod +x calculator.py

# Set the default command to run the calculator
CMD ["python", "calculator.py"]


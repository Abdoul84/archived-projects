# Use an official Python runtime as a base image
FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Copy project files to the container
COPY . /app

# Install required Python libraries
RUN pip install flask gunicorn

# Expose the port your app runs on
EXPOSE 5000

# Define the command to run your application
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]

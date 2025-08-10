FROM public.ecr.aws/lambda/python:3.12

# Copy requirements.txt
COPY src/requirements.txt ${LAMBDA_TASK_ROOT}
# Install the specified packages
RUN pip install -r requirements.txt

COPY src/root.pem /etc/ssl/certs/root.pem

# Copy function code
COPY src/ ${LAMBDA_TASK_ROOT}/src

# Set the CMD to your handler (could also be done as a parameter override outside of the Dockerfile)
CMD ["bash"]
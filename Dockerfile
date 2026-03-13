# Lambda-compatible container image.
# Uses the official AWS Lambda Python base image so the runtime shim,
# bootstrap process, and interface libraries are pre-installed.
FROM public.ecr.aws/lambda/python:3.12

# Install runtime dependencies first so this layer is cached between builds
# that only change application code.
COPY requirements.txt ${LAMBDA_TASK_ROOT}/
RUN pip install --no-cache-dir -r ${LAMBDA_TASK_ROOT}/requirements.txt

# Copy application source code.
COPY src/ ${LAMBDA_TASK_ROOT}/src/

# Tell Lambda where to find the handler: <module_path>.<function_name>
# Module path is relative to LAMBDA_TASK_ROOT (i.e. src/handler.py → src.handler).
CMD ["src.handler.handler"]

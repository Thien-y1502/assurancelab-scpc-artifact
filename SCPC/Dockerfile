FROM python:3.12-slim
WORKDIR /opt/assurancelab
COPY src ./src
COPY common.py ./common.py
COPY SCPC ./SCPC
ENV PYTHONPATH=/opt/assurancelab/src:/opt/assurancelab
CMD ["python", "SCPC/run_scpc_v2.py"]

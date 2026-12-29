# docker build -t run6-repeat .     Network is needed only to build; every run works without it.
FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev git && rm -rf /var/lib/apt/lists/*
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
# the exact version of the published run; the version on PyPI may differ
RUN git clone -q https://github.com/algorithmicsuperintelligence/openevolve /opt/openevolve && cd /opt/openevolve && git checkout -q e01390d5de247f74ad12d83c147a063e5819f632 && rm -rf .git
ENV PYTHONPATH=/opt/openevolve PYTHONDONTWRITEBYTECODE=1
WORKDIR /package

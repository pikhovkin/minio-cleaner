FROM python:3.12.12-slim

MAINTAINER Sergei Pikhovkin
LABEL org.opencontainers.image.source=https://github.com/pikhovkin/minio-cleaner

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    SETTINGS_FILES_FOR_DYNACONF=/app/minio_cleaner/conf_log.yml \
    PATH="${PATH}:/home/app/.local/bin"

WORKDIR /app

RUN adduser --disabled-password --gecos '' app \
    && chown -R app:app /app

USER app

COPY requirements/base.txt ./requirements/base.txt

RUN pip3 install --disable-pip-version-check --no-cache-dir --user -r ./requirements/base.txt

USER root

RUN apt autoremove --purge -y \
  && apt clean \
  && rm -rf \
    /var/lib/apt/lists/* \
    /etc/apt/sources.list.d/*.list \
    /root/.cache/ \
    /var/cache/apt

USER app

COPY minio_cleaner ./minio_cleaner

CMD ["python", "-m", "minio_cleaner"]

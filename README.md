# minio-cleaner

[![Hatch project](https://img.shields.io/badge/%F0%9F%A5%9A-Hatch-4051b5.svg)](https://github.com/pypa/hatch)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

[![Buy me a coffee](https://img.shields.io/badge/Buy%20me%20a%20coffee-FFDD00?logo=buy-me-a-coffee&logoColor=black)](https://www.buymeacoffee.com/pikhovkin)
[![Support me](https://img.shields.io/badge/Support%20me-F16061?logo=ko-fi&logoColor=white&labelColor=F16061)](https://ko-fi.com/pikhovkin)
[![Patreon](https://img.shields.io/badge/Patreon-F96854?logo=patreon)](https://patreon.com/pikhovkin)
[![Liberapay](https://img.shields.io/badge/Liberapay-F6C915?logo=liberapay&logoColor=black)](https://liberapay.com/pikhovkin)

MinIO-cleaner of outdated objects

### How to run

Docker Compose manifest example: remove all objects in two buckets older than 300 seconds and run the removal every 60 seconds.

```yaml
services:
  minio-cleaner:
    image: pikhovkin/minio-cleaner:last
    environment:
      MINIO_CLEANER_ENDPOINT: minio:9000 # MinIO endpoint
      MINIO_CLEANER_ACCESS_KEY: # MinIO access key
      MINIO_CLEANER_SECRET_KEY: # MinIO secret key
      MINIO_CLEANER_SECURE: True # True - https, False - http
      MINIO_CLEANER_BUCKETS: "['bucket-name1', 'backet-name2']" # List of bucket names
      MINIO_CLEANER_OBJECT_TTL: 300 # seconds
      MINIO_CLEANER_DELAY: 60 # seconds
      MINIO_CLEANER_BATCH_OBJECTS_NUM: 100 # Number of batch objects
      MINIO_CLEANER_MAX_PARALLEL_DELETING_BATCHES: 10
    restart: unless-stopped
```

## License

MIT

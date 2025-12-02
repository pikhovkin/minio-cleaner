import asyncio
import datetime
import logging
from itertools import batched

from miniopy_async import Minio, S3Error
from miniopy_async.deleteobjects import DeleteObject

from minio_cleaner.config import settings

MINIO_ENDPOINT = settings.get('ENDPOINT')
MINIO_ACCESS_KEY = settings.get('ACCESS_KEY')
MINIO_SECRET_KEY = settings.get('SECRET_KEY')
MINIO_SECURE = settings.get('SECURE')
DELAY = settings.get('DELAY', 60)
BUCKETS = map(str.strip, settings.get('BUCKETS') or [])
OBJECT_TTL = settings.get('OBJECT_TTL', 60)  # seconds
BATCH_OBJECTS_NUM = settings.get('BATCH_OBJECTS_NUM', 100)  # Number of batch objects
MAX_PARALLEL_DELETING_BATCHES = settings.get('MAX_PARALLEL_DELETING_BATCHES', 10)  # Maximum number of batch to delete

logger = logging.getLogger('console')


async def _clean_objects(client: Minio, bucket_name: str, batch: tuple[DeleteObject], semaphore: asyncio.Semaphore):
    async with semaphore:
        await client.remove_objects(bucket_name, batch)


async def _clean_bucket(bucket_name: str):
    semaphore = asyncio.Semaphore(MAX_PARALLEL_DELETING_BATCHES)
    while True:
        existence_time = datetime.datetime.now(datetime.UTC) - datetime.timedelta(seconds=OBJECT_TTL)
        async with Minio(
            MINIO_ENDPOINT, access_key=MINIO_ACCESS_KEY, secret_key=MINIO_SECRET_KEY, secure=MINIO_SECURE
        ) as client:
            try:
                delete_object_list = (
                    DeleteObject(obj.object_name)
                    for obj in await client.list_objects(bucket_name, recursive=True)
                    if obj.last_modified < existence_time
                )
            except S3Error as err:
                logger.exception(err)
                await asyncio.sleep(DELAY)
                continue

            batches = batched(delete_object_list, BATCH_OBJECTS_NUM)
            tasks = [_clean_objects(client, bucket_name, batch, semaphore) for batch in batches if batch]
            await asyncio.gather(*tasks)

        await asyncio.sleep(DELAY)


async def _clean_buckets():
    await asyncio.gather(*(_clean_bucket(bucket) for bucket in BUCKETS if bucket))


def clean_up():
    try:
        asyncio.run(_clean_buckets())
    except KeyboardInterrupt:
        ...


if __name__ == '__main__':
    clean_up()

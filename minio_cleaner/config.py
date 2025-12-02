import logging
import logging.config as log_config

from dynaconf import Dynaconf

settings = Dynaconf(
    envvar_prefix='MINIO_CLEANER',
    load_dotenv=True,
    env_switcher='MINIO_CLEANER_MODE',
)
log_config.dictConfig(settings.get('LOGGING') or {'version': 1})

logger = logging.getLogger('console')
if not logger.handlers:
    logger.addHandler(logging.NullHandler())

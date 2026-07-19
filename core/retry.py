import time
from functools import wraps

from core.logger import logger
from core.settings import settings
from core.exceptions import LLMError


def retry(func):
    """
    Retry decorator for transient LLM failures.
    Wraps the final failure in LLMError so callers
    get a specific, catchable exception type.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):

        last_exception = None

        for attempt in range(1, settings.MAX_RETRIES + 1):

            try:
                return func(*args, **kwargs)

            except Exception as error:

                last_exception = error

                logger.warning(
                    "Retry %s/%s for '%s' failed: %s",
                    attempt,
                    settings.MAX_RETRIES,
                    func.__name__,
                    error,
                )

                if attempt < settings.MAX_RETRIES:
                    time.sleep(settings.RETRY_DELAY)

        logger.error(
            "'%s' failed after %s retries.",
            func.__name__,
            settings.MAX_RETRIES,
        )

        raise LLMError(
            f"'{func.__name__}' failed after {settings.MAX_RETRIES} retries."
        ) from last_exception

    return wrapper
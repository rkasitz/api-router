import logging

from canvass_api import api as canvass_api
from dotenv import load_dotenv
from eviction_api import api as eviction_api
from fastapi import FastAPI
from fastapi.concurrency import asynccontextmanager

logger = logging.getLogger(__name__)


def init_logger():
    level = logging.DEBUG
    logging.basicConfig(level=level)
    logger.info(f"logger created at level {level}")


async def onStart(app: FastAPI):
    load_dotenv()
    init_logger()


@asynccontextmanager
async def lifespan(api):
    load_dotenv()
    init_logger()
    yield


router = FastAPI(lifespan=lifespan)
router.mount("/canvass-api", canvass_api)
router.mount("/eviction-api", eviction_api)


@router.get("/health")
def health():
    logger.debug("health check")
    return {"status": "ok"}

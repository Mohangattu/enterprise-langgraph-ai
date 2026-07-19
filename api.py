from fastapi import FastAPI, HTTPException

from schemes.request import ChatRequest
from schemes.response import ChatResponse

from services.chat_services import ChatService

from core.logger import logger
from core.exceptions import (
    ValidationError,
    GraphExecutionError,
)

app = FastAPI(
    title="Enterprise Multi-Agent AI System",
    version="1.0.0",
    description="Production Ready Enterprise Multi-Agent AI System"
)


@app.get("/")
def home():
    return {
        "message": "Enterprise Multi-Agent AI System is running."
    }


@app.post(
    "/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):

    try:

        if not request.query.strip():
            raise ValidationError(
                "Query cannot be empty."
            )

        result = ChatService.chat(
            query=request.query,
            thread_id=request.thread_id
        )

        return ChatResponse(
            response=result["final_response"]
        )

    except ValidationError as e:

        logger.warning(str(e))

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except GraphExecutionError as e:

        logger.exception(e)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    except Exception as e:

        logger.exception(e)

        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )
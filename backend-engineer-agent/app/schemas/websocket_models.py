from pydantic import BaseModel, Field
from typing import List, Optional, Any
from enum import Enum

class MessageStatus(str, Enum):
    PROCESSING = "processing"
    SUCCESS = "success"
    ERROR = "error"

class InferenceRequest(BaseModel):
    request_id: str
    input_data: List[float]

class InferenceResponse(BaseModel):
    request_id: str
    status: MessageStatus
    payload: Optional[Any] = None
    error_message: Optional[str] = None

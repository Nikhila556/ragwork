from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

class ModelName(str, Enum):
    # Ensures only predefined values are used.
    # If you try to use a value that is not in the list, it will raise a ValueError.
    GPT4_O = "gpt-4o"
    GPT4_O_MINI = "gpt-4o-mini"

class QueryInput(BaseModel):
    # This model validates input for a query request
    question: str
    session_id: str = Field(default=None)
    model: ModelName = Field(default=ModelName.GPT4_O_MINI)

class QueryResponse(BaseModel):
    # Defines the expected structure of an API response.
    answer: str
    session_id: str
    model: ModelName

class DocumentInfo(BaseModel):
    #Helps track uploaded documents with timestamps.
    id: int
    filename: str
    upload_timestamp: datetime

class DeleteFileRequest(BaseModel):
    file_id: int
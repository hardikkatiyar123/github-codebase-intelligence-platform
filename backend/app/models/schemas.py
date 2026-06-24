from pydantic import BaseModel, HttpUrl
from typing import List, Optional

# --- Requests ---

class AnalyzeRequest(BaseModel):
    repo_url: str

class ChatRequest(BaseModel):
    repo_id: str
    question: str

# --- Responses ---

class FolderExplanation(BaseModel):
    path: str
    description: str

class AnalyzeResponse(BaseModel):
    project_name: str
    repo_id: str  # Unique identifier for the cloned repo
    tech_stack: List[str]
    architecture_summary: str
    entry_points: List[str]
    folders: List[FolderExplanation]

class ChatResponse(BaseModel):
    answer: str

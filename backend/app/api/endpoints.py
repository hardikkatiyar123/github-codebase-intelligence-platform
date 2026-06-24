from fastapi import APIRouter, HTTPException
from app.models.schemas import AnalyzeRequest, AnalyzeResponse, ChatRequest, ChatResponse, FolderExplanation
from app.services.git_service import clone_repository, get_repo_path
from app.services.analyzer_service import analyze_repository
from app.services.llm_service import generate_architecture_summary, answer_chat_question
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.get("/health")
def health_check():
    return {"status": "healthy"}

@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_repo(request: AnalyzeRequest):
    logger.info(f"Analyzing repository: {request.repo_url}")
    try:
        repo_id = clone_repository(request.repo_url)
        repo_path = get_repo_path(repo_id)
        
        # Local analysis
        analysis_data = analyze_repository(repo_path)
        tech_stack = analysis_data["tech_stack"]
        entry_points = analysis_data["entry_points"]
        file_tree = analysis_data["file_tree"]
        
        # LLM analysis
        llm_summary = await generate_architecture_summary(request.repo_url, tech_stack, file_tree)
        
        folders = [FolderExplanation(**f) for f in llm_summary.get("folders", [])]
        
        return AnalyzeResponse(
            project_name=llm_summary.get("project_name", "Unknown Project"),
            repo_id=repo_id,
            tech_stack=tech_stack,
            architecture_summary=llm_summary.get("architecture_summary", "No summary available."),
            entry_points=entry_points,
            folders=folders
        )
    except Exception as e:
        logger.error(f"Error analyzing repository: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/chat", response_model=ChatResponse)
async def chat_repo(request: ChatRequest):
    try:
        repo_path = get_repo_path(request.repo_id)
        
        # Get basic context again
        analysis_data = analyze_repository(repo_path)
        context = f"Tech Stack: {', '.join(analysis_data['tech_stack'])}\n"
        context += f"Entry Points: {', '.join(analysis_data['entry_points'])}\n"
        context += f"File Tree (truncated): {chr(10).join(analysis_data['file_tree'][:500])}\n"
        
        answer = await answer_chat_question(request.question, context)
        return ChatResponse(answer=answer)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Error in chat: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

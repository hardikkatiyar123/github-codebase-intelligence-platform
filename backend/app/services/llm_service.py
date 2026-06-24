import json
from openai import AsyncOpenAI
from app.core.config import settings

# Setup client based on whether the API key is for Groq or OpenAI
api_key = settings.OPENAI_API_KEY
base_url = None
is_groq = False

if api_key and api_key.startswith("gsk_"):
    base_url = "https://api.groq.com/openai/v1"
    is_groq = True

client = AsyncOpenAI(api_key=api_key, base_url=base_url)

SUMMARY_MODEL = "llama-3.3-70b-versatile" if is_groq else "gpt-4o"
CHAT_MODEL = "llama-3.1-8b-instant" if is_groq else "gpt-4o"

async def generate_architecture_summary(repo_url: str, tech_stack: list, file_tree: list) -> dict:
    prompt = f"""
    You are an expert software architect. Analyze the repository structure and purpose.
    Repository URL: {repo_url}
    Tech Stack Detected: {', '.join(tech_stack)}
    
    File Tree (truncated if large):
    {chr(10).join(file_tree[:500])}
    
    Return a JSON object with EXACTLY the following keys:
    - "project_name": A string representing the guessed name for the project (e.g., from repo URL or files).
    - "architecture_summary": A 2-3 paragraph summary of the architecture, what the project does, and how it works.
    - "folders": A list of objects, each containing "path" (the folder name) and "description" (what this folder likely contains based on standard conventions). Focus on root level folders.
    """
    
    try:
        response = await client.chat.completions.create(
            model=SUMMARY_MODEL,
            response_format={ "type": "json_object" },
            messages=[
                {"role": "system", "content": "You output JSON matching the requested schema exactly."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2
        )
        result = json.loads(response.choices[0].message.content)
        return result
    except Exception as e:
        return {
            "project_name": repo_url.split('/')[-1] if '/' in repo_url else "Unknown Project",
            "architecture_summary": "Failed to generate architecture summary. " + str(e),
            "folders": []
        }

async def answer_chat_question(question: str, context: str) -> str:
    prompt = f"""
    You are an expert codebase assistant. Answer the user's question about the repository.
    
    Context (File Tree and metadata):
    {context}
    
    Question: {question}
    """
    
    try:
        response = await client.chat.completions.create(
            model=CHAT_MODEL,
            messages=[
                {"role": "system", "content": "You are a helpful senior software engineer answering questions about a codebase. Provide code examples if appropriate and be concise but informative."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )
        return response.choices[0].message.content or "No answer generated."
    except Exception as e:
        return f"Error communicating with LLM: {str(e)}"

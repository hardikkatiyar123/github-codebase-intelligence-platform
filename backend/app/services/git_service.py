import os
import shutil
import tempfile
import uuid
from git import Repo

# Simple in-memory store for cloned repositories
REPO_STORE = {}

def clone_repository(repo_url: str) -> str:
    repo_id = str(uuid.uuid4())
    temp_dir = tempfile.mkdtemp(prefix=f"repo_{repo_id}_")
    try:
        # Clone only the latest commit to save time and space
        Repo.clone_from(repo_url, temp_dir, depth=1)
    except Exception as e:
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise ValueError(f"Failed to clone repository: {e}")
    
    REPO_STORE[repo_id] = temp_dir
    return repo_id

def get_repo_path(repo_id: str) -> str:
    path = REPO_STORE.get(repo_id)
    if not path or not os.path.exists(path):
        raise ValueError("Repository not found or has been cleaned up.")
    return path

def cleanup_repository(repo_id: str):
    path = REPO_STORE.get(repo_id)
    if path and os.path.exists(path):
        shutil.rmtree(path, ignore_errors=True)
        if repo_id in REPO_STORE:
            del REPO_STORE[repo_id]

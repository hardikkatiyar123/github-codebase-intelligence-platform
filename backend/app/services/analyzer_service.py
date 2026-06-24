import os

TECH_STACK_INDICATORS = {
    "requirements.txt": "Python",
    "Pipfile": "Python",
    "pyproject.toml": "Python",
    "package.json": "Node.js",
    "Cargo.toml": "Rust",
    "pom.xml": "Java",
    "build.gradle": "Java",
    "go.mod": "Go",
    "CMakeLists.txt": "C/C++",
    "Gemfile": "Ruby",
    "composer.json": "PHP"
}

ENTRY_POINTS_INDICATORS = {
    "main.py", "app.py", "server.py", "manage.py",
    "index.js", "server.js", "app.js",
    "main.rs", "main.go", "App.java"
}

def analyze_repository(repo_path: str):
    tech_stack = set()
    entry_points = []
    file_tree = []
    folders_set = set()
    
    for root, dirs, files in os.walk(repo_path):
        if ".git" in root:
            continue
            
        rel_path = os.path.relpath(root, repo_path)
        if rel_path == ".":
            rel_path = ""
        else:
            folders_set.add(rel_path.split(os.sep)[0])
            
        for file in files:
            file_rel_path = os.path.join(rel_path, file) if rel_path else file
            file_tree.append(file_rel_path)
            
            # Detect tech stack
            if file in TECH_STACK_INDICATORS:
                tech_stack.add(TECH_STACK_INDICATORS[file])
            
            # Detect entry points
            if file in ENTRY_POINTS_INDICATORS:
                entry_points.append(file_rel_path)

    # Detect frameworks from package.json or requirements.txt if possible
    # We can do this more advanced by reading file contents, but let's keep it simple for now

    return {
        "tech_stack": list(tech_stack) if tech_stack else ["Unknown"],
        "entry_points": entry_points,
        "file_tree": file_tree,
        "root_folders": list(folders_set)
    }

def get_file_content(repo_path: str, filepath: str) -> str:
    full_path = os.path.join(repo_path, filepath)
    if not os.path.exists(full_path):
        return ""
    try:
        with open(full_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception:
        return "[Binary or unreadable file]"

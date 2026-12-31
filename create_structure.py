from pathlib import Path

# Project Folders
folders = [
    "app",
    "app/templates",
    "app/static/css",
    "app/static/js",
    "worker",
    "infra",
    "scripts",
    "docs",
]

files = [
    # root files
    "requirements.txt",
    ".env",
    ".env.example",
    ".gitignore",
    "README.md",

    # Backend
    "app/__init__.py",
    "app/main.py",
    "app/config.py",
    "app/db.py",
    "app/aws.py",
    "app/vector.py",
    "app/rag.py",
    "app/memory.py",
    "app/guardrails.py",
    "app/graph.py",
    "app/observability.py",

    # frontend
    "app/templates/index.html",
    "app/static/css/style.css",
    "app/static/js/script.js",

    # Document injestion
    "worker/__init__.py",
    "worker/ingest.py",

    # Database
    "infra/init_db.py",
    "infra/schema.sql",

    # Documentation
    "docs/SETUP.md",
    "docs/LANGFUSE_OBSERVABILITY.md",
]

def create_structure():
    for folder in folders:
        Path(folder).mkdir(parents=True, exist_ok=True)

    for file in files:
        Path(file).parent.mkdir(parents=True, exist_ok=True)
        Path(file).touch(exist_ok=True)
    
    print("Project structure created successfully. ")
    print("Folders created:", len(folders))
    print("Files created:", len(files))

if __name__ == "__main__":
    create_structure()


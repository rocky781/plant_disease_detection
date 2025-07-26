import os
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

def create_folder_structure():
    """Create the complete folder structure for the project."""
    
    # Define the project root
    project_root = Path("artifacts")
    
    # Define all directories to create
    directories = [
        "artifacts",
        "artifacts/data_ingestion",
        "artifacts/data_preparation",
        "artifacts/prepare_base_model",
        "artifacts/model_trainer",
        "artifacts/model_evaluation",
        "artifacts/pretrained_models",
        "config",
        "model",
        "research",
        "templates",
        "src/cnnClassifier/__init__",
        "src/cnnClassifier/components/__init__",
        "src/cnnClassifier/config/__init__",
        "src/cnnClassifier/constants/__init__",
        "src/cnnClassifier/entity/__init__",
        "src/cnnClassifier/pipeline/__init__",
        "src/cnnClassifier/utils/__init__",
    ]
    
    for directory in directories:
        path = Path(directory)
        path.mkdir(parents=True, exist_ok=True)
        logger.info(f"Created directory: {directory}")
    
    # Create empty __init__ files
    init_files = [
        "src/__init__",
        "src/cnnClassifier/__init__",
        "src/cnnClassifier/components/__init__",
        "src/cnnClassifier/config/__init__",
        "src/cnnClassifier/constants/__init__",
        "src/cnnClassifier/entity/__init__",
        "src/cnnClassifier/pipeline/__init__",
        "src/cnnClassifier/utils/__init__",
    ]
    
    for init_file in init_files:
        path = Path(f"{init_file}.py")
        if not path.exists() or path.stat().st_size == 0:
            path.touch()
            logger.info(f"Created file: {init_file}.py")
    
    # Create template files
    template_files = {
        "templates/index.html": """<!DOCTYPE html>
<html>
<head>
    <title>Plant Disease Detection</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 50px; }
        .container { max-width: 600px; margin: auto; }
        input[type="file"] { margin: 20px 0; }
        button { padding: 10px 20px; background: #4CAF50; color: white; border: none; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Plant Disease Detection</h1>
        <form action="/predict" method="post" enctype="multipart/form-data">
            <input type="file" name="file" accept="image/*" required>
            <button type="submit">Predict</button>
        </form>
    </div>
</body>
</html>"""
    }
    
    for file_path, content in template_files.items():
        path = Path(file_path)
        if not path.exists() or path.stat().st_size == 0:
            path.write_text(content)
            logger.info(f"Created template file: {file_path}")
    
    logger.info("Folder structure created successfully!")

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="[%(asctime)s] %(levelname)s - %(message)s"
    )
    create_folder_structure()

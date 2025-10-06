# save as: create_project_structure.py

import os
import json

def create_project_structure():
    """Create the InsureTech Analytics Platform project structure"""
    
    # Define the project structure
    directories = [
        ".github/workflows",
        "infrastructure/terraform/environments/dev",
        "infrastructure/terraform/environments/uat", 
        "infrastructure/terraform/environments/prod",
        "infrastructure/terraform/modules",
        "infrastructure/docker",
        "src/pipelines/bronze",
        "src/pipelines/silver",
        "src/pipelines/gold",
        "src/transformations",
        "src/utils",
        "src/config",
        "tests/unit",
        "tests/integration",
        "tests/fixtures",
        "data/sample",
        "data/generators",
        "notebooks/exploration",
        "notebooks/development",
        "orchestration/airflow/dags",
        "orchestration/airflow/plugins",
        "orchestration/databricks_workflows",
        "monitoring/queries",
        "monitoring/dashboards",
        "docs/architecture",
        "docs/api",
        "docs/runbooks",
        "scripts/setup",
        "scripts/deployment"
    ]
    
    # Create directories
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Created: {directory}")
    
    # Create __init__.py files for Python packages
    python_packages = [
        "src/pipelines/bronze",
        "src/pipelines/silver",
        "src/pipelines/gold",
        "src/transformations",
        "src/utils",
        "src/config",
        "tests/unit",
        "tests/integration"
    ]
    
    for package in python_packages:
        init_file = os.path.join(package, "__init__.py")
        open(init_file, 'a').close()
        print(f"Created: {init_file}")
    
    print("\n✅ Project structure created successfully!")

if __name__ == "__main__":
    create_project_structure()
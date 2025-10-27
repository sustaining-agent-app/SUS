
from datetime import datetime

def fetch_ecr_data():
    return {
        "type": "ECR",
        "id": "6e93350d-f6ad-4f83-b996-62f09d4510b8",
        "status": "Open",
        "created": str(datetime.now()),
        "stakeholders": ["John Doe", "Jane Smith"]
    }

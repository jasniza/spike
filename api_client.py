import requests
import pandas as pd
from datetime import datetime
from config import ICU_API_URL, ICU_API_KEY

class ICUJPMClient:
    def __init__(self):
        self.base_url = ICU_API_URL
        self.headers = {
            "Authorization": f"Bearer {ICU_API_KEY}",
            "Content-Type": "application/json"
        }
    
    def sync_projects_from_icu(self):
        """Fetch projects from ICU JPM API"""
        try:
            response = requests.get(f"{self.base_url}/projects", headers=self.headers, timeout=30)
            response.raise_for_status()
            data = response.json()
            return pd.DataFrame(data.get('projects', []))
        except Exception as e:
            print(f"Failed to sync from ICU: {e}")
            return pd.DataFrame()
    
    def sync_project_updates(self, project_id):
        """Fetch single project updates from ICU"""
        try:
            response = requests.get(f"{self.base_url}/projects/{project_id}", headers=self.headers, timeout=30)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Failed to get project {project_id}: {e}")
            return None
    
    def send_project_update_to_icu(self, project_id, progress, expenditure, remark):
        """Send project update back to ICU JPM system"""
        try:
            payload = {
                "project_id": project_id,
                "progress": progress,
                "expenditure": expenditure,
                "remark": remark,
                "updated_at": datetime.now().isoformat()
            }
            response = requests.put(
                f"{self.base_url}/projects/{project_id}/update",
                json=payload,
                headers=self.headers,
                timeout=30
            )
            response.raise_for_status()
            return True
        except Exception as e:
            print(f"Failed to send update to ICU: {e}")
            return False

# Mock API for testing (remove in production)
class MockICUClient:
    def sync_projects_from_icu(self):
        return pd.DataFrame({
            'project_id': ['ICU-001', 'ICU-002'],
            'name': ['Projek Persekutuan 1', 'Projek Persekutuan 2'],
            'allocation': [100, 200],
            'progress': [50, 25]
        })
    
    def sync_project_updates(self, project_id):
        return {'status': 'success', 'project_id': project_id}
    
    def send_project_update_to_icu(self, project_id, progress, expenditure, remark):
        print(f"Mock: Sent update for {project_id}: {progress}%")
        return True
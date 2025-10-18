import os
import base64
import requests
from dotenv import load_dotenv

load_dotenv()

class GitHubHandler:
    def __init__(self):
        self.token = os.getenv("GITHUB_TOKEN")
        self.username = os.getenv("GITHUB_USERNAME")
        self.api_base = "https://api.github.com"
        
        if not self.token or not self.username:
            print("Warning: GITHUB_TOKEN or GITHUB_USERNAME not found in environment variables")
    
    def create_repo(self, repo_name, description):
        if not self.token or not self.username:
            return False
        
        try:
            url = f"{self.api_base}/user/repos"
            headers = {
                "Authorization": f"token {self.token}",
                "Accept": "application/vnd.github.v3+json"
            }
            data = {
                "name": repo_name,
                "description": description,
                "private": False,
                "auto_init": True
            }
            
            response = requests.post(url, headers=headers, json=data)
            
            if response.status_code == 201:
                return True
            elif response.status_code == 422:
                error_data = response.json()
                if "errors" in error_data and any("already exists" in str(e) for e in error_data.get("errors", [])):
                    print(f"Repository {repo_name} already exists")
                    return True
                else:
                    print(f"GitHub API Error: {error_data}")
                    return False
            else:
                print(f"GitHub API Error: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"GitHub create repo error: {str(e)}")
            return False
    
    def upload_file(self, repo_name, file_path):
        if not self.token or not self.username:
            return False
        
        try:
            with open(file_path, 'rb') as f:
                content = f.read()
            
            encoded_content = base64.b64encode(content).decode('utf-8')
            
            file_name = os.path.basename(file_path)
            
            url = f"{self.api_base}/repos/{self.username}/{repo_name}/contents/{file_name}"
            headers = {
                "Authorization": f"token {self.token}",
                "Accept": "application/vnd.github.v3+json"
            }
            
            get_response = requests.get(url, headers=headers)
            
            data = {
                "message": f"Add {file_name}",
                "content": encoded_content
            }
            
            if get_response.status_code == 200:
                existing_file = get_response.json()
                data["sha"] = existing_file["sha"]
                data["message"] = f"Update {file_name}"
            
            response = requests.put(url, headers=headers, json=data)
            
            if response.status_code in [201, 200]:
                return True
            else:
                print(f"GitHub file upload error: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"GitHub upload file error: {str(e)}")
            return False

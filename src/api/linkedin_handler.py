import os
import requests
from dotenv import load_dotenv

load_dotenv()

class LinkedInHandler:
    def __init__(self):
        self.access_token = os.getenv("LINKEDIN_ACCESS_TOKEN")
        self.api_base = "https://api.linkedin.com/v2"
        
        if not self.access_token:
            print("Warning: LINKEDIN_ACCESS_TOKEN not found in environment variables")
    
    def post_update(self, text):
        if not self.access_token:
            return False
        
        try:
            me_url = f"{self.api_base}/me"
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json",
                "X-Restli-Protocol-Version": "2.0.0"
            }
            
            me_response = requests.get(me_url, headers=headers)
            
            if me_response.status_code != 200:
                print(f"LinkedIn API Error getting user info: {me_response.status_code} - {me_response.text}")
                return False
            
            user_id = me_response.json().get("id")
            
            if not user_id:
                print("Could not get LinkedIn user ID")
                return False
            
            post_url = f"{self.api_base}/ugcPosts"
            post_data = {
                "author": f"urn:li:person:{user_id}",
                "lifecycleState": "PUBLISHED",
                "specificContent": {
                    "com.linkedin.ugc.ShareContent": {
                        "shareCommentary": {
                            "text": text
                        },
                        "shareMediaCategory": "NONE"
                    }
                },
                "visibility": {
                    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
                }
            }
            
            response = requests.post(post_url, headers=headers, json=post_data)
            
            if response.status_code in [201, 200]:
                return True
            else:
                print(f"LinkedIn post error: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"LinkedIn post error: {str(e)}")
            return False

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class OpenAIHandler:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("Warning: OPENAI_API_KEY not found in environment variables")
            self.client = None
        else:
            self.client = OpenAI(api_key=api_key)
    
    def analyze_project(self, file_content, file_name):
        if not self.client:
            return None
        
        try:
            prompt = f"""Analyze this project file and provide a comprehensive analysis.

File name: {file_name}
File content:
{file_content[:3000]}

Please provide:
1. A creative, catchy project title (max 60 characters)
2. A detailed project description (2-3 paragraphs)
3. A clean GitHub repository name (lowercase, hyphens, no spaces)
4. A professional LinkedIn post with relevant hashtags

Format your response as JSON with these keys:
- title
- description
- repo_name
- linkedin_post

The LinkedIn post should be engaging, highlight the project's value, and include 3-5 relevant hashtags."""

            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that analyzes code projects and generates professional descriptions. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            content = response.choices[0].message.content
            if not content:
                return None
            
            result_text = content.strip()
            
            if result_text.startswith("```json"):
                result_text = result_text[7:]
            if result_text.endswith("```"):
                result_text = result_text[:-3]
            result_text = result_text.strip()
            
            import json
            analysis = json.loads(result_text)
            
            return analysis
            
        except Exception as e:
            print(f"OpenAI API Error: {str(e)}")
            return None
    
    def generate_commit_message(self, file_name):
        if not self.client:
            return f"Add {file_name}"
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Generate a concise git commit message."},
                    {"role": "user", "content": f"Generate a commit message for adding this file: {file_name}"}
                ],
                temperature=0.5,
                max_tokens=50
            )
            
            content = response.choices[0].message.content
            return content.strip() if content else f"Add {file_name}"
        except Exception as e:
            return f"Add {file_name}"

import os

class FileAnalyzer:
    def read_file(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return content
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='latin-1') as f:
                    content = f.read()
                return content
            except Exception as e:
                return f"Binary file or unable to read: {str(e)}"
        except Exception as e:
            return f"Error reading file: {str(e)}"
    
    def get_file_extension(self, file_path):
        return os.path.splitext(file_path)[1].lower()
    
    def detect_project_type(self, file_path):
        ext = self.get_file_extension(file_path)
        
        project_types = {
            '.py': 'Python',
            '.js': 'JavaScript',
            '.ts': 'TypeScript',
            '.java': 'Java',
            '.cpp': 'C++',
            '.c': 'C',
            '.rb': 'Ruby',
            '.go': 'Go',
            '.rs': 'Rust',
            '.php': 'PHP',
            '.html': 'HTML',
            '.css': 'CSS',
            '.json': 'JSON',
            '.md': 'Markdown',
            '.txt': 'Text'
        }
        
        return project_types.get(ext, 'Unknown')

import customtkinter as ctk
from tkinter import filedialog
import threading
import os
from src.api.openai_handler import OpenAIHandler
from src.api.github_handler import GitHubHandler
from src.api.linkedin_handler import LinkedInHandler
from src.utils.file_analyzer import FileAnalyzer

class AutoUploaderApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("AI AutoUploader")
        self.geometry("1000x800")
        self.resizable(True, True)
        
        self.selected_file_path = None
        self.ai_handler = OpenAIHandler()
        self.github_handler = GitHubHandler()
        self.linkedin_handler = LinkedInHandler()
        self.file_analyzer = FileAnalyzer()
        
        self.setup_ui()
        
    def setup_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.grid(row=0, column=0, padx=20, pady=20, sticky="ew")
        
        title_label = ctk.CTkLabel(
            header_frame,
            text="✨ AI AutoUploader",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title_label.pack(pady=(0, 5))
        
        subtitle_label = ctk.CTkLabel(
            header_frame,
            text="Upload your projects to GitHub and LinkedIn with AI magic",
            font=ctk.CTkFont(size=14),
            text_color="gray"
        )
        subtitle_label.pack()
        
        main_container = ctk.CTkFrame(self)
        main_container.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
        main_container.grid_columnconfigure(0, weight=1)
        main_container.grid_rowconfigure(2, weight=1)
        
        file_frame = ctk.CTkFrame(main_container)
        file_frame.grid(row=0, column=0, padx=15, pady=15, sticky="ew")
        file_frame.grid_columnconfigure(1, weight=1)
        
        file_label = ctk.CTkLabel(file_frame, text="Project File/Folder:", font=ctk.CTkFont(size=14, weight="bold"))
        file_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        self.file_path_label = ctk.CTkLabel(
            file_frame,
            text="No file selected",
            font=ctk.CTkFont(size=12),
            text_color="gray",
            anchor="w"
        )
        self.file_path_label.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        
        self.select_file_btn = ctk.CTkButton(
            file_frame,
            text="📁 Select File",
            command=self.select_file,
            font=ctk.CTkFont(size=13, weight="bold"),
            height=40,
            corner_radius=10
        )
        self.select_file_btn.grid(row=0, column=2, padx=10, pady=10)
        
        fields_frame = ctk.CTkFrame(main_container)
        fields_frame.grid(row=1, column=0, padx=15, pady=(0, 15), sticky="ew")
        fields_frame.grid_columnconfigure(1, weight=1)
        
        ctk.CTkLabel(fields_frame, text="Title:", font=ctk.CTkFont(size=13, weight="bold")).grid(
            row=0, column=0, padx=10, pady=8, sticky="w"
        )
        self.title_entry = ctk.CTkEntry(fields_frame, placeholder_text="AI will generate...", height=35)
        self.title_entry.grid(row=0, column=1, padx=10, pady=8, sticky="ew")
        
        ctk.CTkLabel(fields_frame, text="Description:", font=ctk.CTkFont(size=13, weight="bold")).grid(
            row=1, column=0, padx=10, pady=8, sticky="nw", rowspan=1
        )
        self.description_text = ctk.CTkTextbox(fields_frame, height=100, wrap="word")
        self.description_text.grid(row=1, column=1, padx=10, pady=8, sticky="ew")
        self.description_text.insert("1.0", "AI will generate a detailed description...")
        self.description_text.configure(text_color="gray")
        
        ctk.CTkLabel(fields_frame, text="Repo Name:", font=ctk.CTkFont(size=13, weight="bold")).grid(
            row=2, column=0, padx=10, pady=8, sticky="w"
        )
        self.repo_entry = ctk.CTkEntry(fields_frame, placeholder_text="AI will generate...", height=35)
        self.repo_entry.grid(row=2, column=1, padx=10, pady=8, sticky="ew")
        
        ctk.CTkLabel(fields_frame, text="LinkedIn Post:", font=ctk.CTkFont(size=13, weight="bold")).grid(
            row=3, column=0, padx=10, pady=8, sticky="nw"
        )
        self.linkedin_text = ctk.CTkTextbox(fields_frame, height=100, wrap="word")
        self.linkedin_text.grid(row=3, column=1, padx=10, pady=8, sticky="ew")
        self.linkedin_text.insert("1.0", "AI will generate a professional LinkedIn post...")
        self.linkedin_text.configure(text_color="gray")
        
        log_frame = ctk.CTkFrame(main_container)
        log_frame.grid(row=2, column=0, padx=15, pady=(0, 15), sticky="nsew")
        log_frame.grid_columnconfigure(0, weight=1)
        log_frame.grid_rowconfigure(1, weight=1)
        
        log_header = ctk.CTkLabel(
            log_frame,
            text="📋 Activity Log",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w"
        )
        log_header.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")
        
        self.log_text = ctk.CTkTextbox(log_frame, height=200, wrap="word", state="disabled")
        self.log_text.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="nsew")
        
        button_frame = ctk.CTkFrame(main_container, fg_color="transparent")
        button_frame.grid(row=3, column=0, padx=15, pady=(0, 15), sticky="ew")
        button_frame.grid_columnconfigure(0, weight=1)
        
        self.upload_btn = ctk.CTkButton(
            button_frame,
            text="🚀 Upload Project",
            command=self.start_upload,
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            corner_radius=12,
            fg_color="#3b82f6",
            hover_color="#2563eb"
        )
        self.upload_btn.grid(row=0, column=0, pady=10, sticky="ew", padx=100)
        
        self.log_message("✅ App initialized. Select a file to begin.", "success")
        
    def select_file(self):
        file_path = filedialog.askopenfilename(
            title="Select Project File",
            filetypes=[
                ("All Files", "*.*"),
                ("Python Files", "*.py"),
                ("JavaScript Files", "*.js"),
                ("Text Files", "*.txt"),
            ]
        )
        
        if file_path:
            self.selected_file_path = file_path
            self.file_path_label.configure(text=os.path.basename(file_path), text_color="white")
            self.log_message(f"📂 Selected: {os.path.basename(file_path)}", "info")
            
            threading.Thread(target=self.analyze_file, daemon=True).start()
    
    def analyze_file(self):
        if not self.selected_file_path:
            return
            
        self.after(0, lambda: self.log_message("🔍 Analyzing project with AI...", "info"))
        self.after(0, lambda: self.update_ui_state(analyzing=True))
        
        try:
            file_content = self.file_analyzer.read_file(self.selected_file_path)
            file_name = os.path.basename(self.selected_file_path)
            
            analysis = self.ai_handler.analyze_project(file_content, file_name)
            
            if analysis:
                self.after(0, lambda a=analysis: self._update_analysis_ui(a))
            else:
                self.after(0, lambda: self.log_message("❌ AI analysis failed. Please check your API key.", "error"))
        except Exception as e:
            self.after(0, lambda e=e: self.log_message(f"❌ Error analyzing file: {str(e)}", "error"))
        finally:
            self.after(0, lambda: self.update_ui_state(analyzing=False))
    
    def _update_analysis_ui(self, analysis):
        self.title_entry.delete(0, "end")
        self.title_entry.insert(0, analysis.get("title", ""))
        
        self.description_text.configure(state="normal", text_color="white")
        self.description_text.delete("1.0", "end")
        self.description_text.insert("1.0", analysis.get("description", ""))
        
        self.repo_entry.delete(0, "end")
        self.repo_entry.insert(0, analysis.get("repo_name", ""))
        
        self.linkedin_text.configure(state="normal", text_color="white")
        self.linkedin_text.delete("1.0", "end")
        self.linkedin_text.insert("1.0", analysis.get("linkedin_post", ""))
        
        self.log_message("✅ AI analysis complete! Review and edit fields if needed.", "success")
    
    def start_upload(self):
        if not self.selected_file_path:
            self.log_message("⚠️ Please select a file first.", "warning")
            return
        
        title = self.title_entry.get().strip()
        description = self.description_text.get("1.0", "end").strip()
        repo_name = self.repo_entry.get().strip()
        linkedin_post = self.linkedin_text.get("1.0", "end").strip()
        
        if not title or not repo_name:
            self.log_message("⚠️ Title and repo name are required.", "warning")
            return
        
        threading.Thread(
            target=self.upload_process,
            args=(title, description, repo_name, linkedin_post),
            daemon=True
        ).start()
    
    def upload_process(self, title, description, repo_name, linkedin_post):
        self.after(0, lambda: self.update_ui_state(uploading=True))
        
        try:
            self.after(0, lambda: self.log_message("🔧 Creating GitHub repository...", "info"))
            repo_created = self.github_handler.create_repo(repo_name, description)
            
            if not repo_created:
                self.after(0, lambda: self.log_message("❌ Failed to create GitHub repo. Check your token and username.", "error"))
                self.after(0, lambda: self.update_ui_state(uploading=False))
                return
            
            self.after(0, lambda: self.log_message("✅ GitHub repository created successfully!", "success"))
            
            self.after(0, lambda: self.log_message("📤 Uploading file to GitHub...", "info"))
            file_uploaded = self.github_handler.upload_file(
                repo_name,
                self.selected_file_path
            )
            
            if file_uploaded:
                self.after(0, lambda: self.log_message("✅ File uploaded to GitHub!", "success"))
            else:
                self.after(0, lambda: self.log_message("⚠️ File upload had issues, but repo was created.", "warning"))
            
            self.after(0, lambda: self.log_message("📱 Posting to LinkedIn...", "info"))
            linkedin_posted = self.linkedin_handler.post_update(linkedin_post)
            
            if linkedin_posted:
                self.after(0, lambda: self.log_message("✅ Posted to LinkedIn successfully!", "success"))
            else:
                self.after(0, lambda: self.log_message("⚠️ LinkedIn posting failed. Check your access token.", "warning"))
            
            self.after(0, lambda: self.log_message("🎉 Upload complete! Your project is live!", "success"))
            
        except Exception as e:
            self.after(0, lambda e=e: self.log_message(f"❌ Upload error: {str(e)}", "error"))
        finally:
            self.after(0, lambda: self.update_ui_state(uploading=False))
    
    def log_message(self, message, level="info"):
        self.log_text.configure(state="normal")
        
        colors = {
            "info": "#60a5fa",
            "success": "#34d399",
            "warning": "#fbbf24",
            "error": "#f87171"
        }
        
        color = colors.get(level, "white")
        
        self.log_text.insert("end", f"{message}\n")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")
    
    def update_ui_state(self, analyzing=False, uploading=False):
        if analyzing or uploading:
            self.select_file_btn.configure(state="disabled")
            self.upload_btn.configure(state="disabled")
            if uploading:
                self.upload_btn.configure(text="⏳ Uploading...")
        else:
            self.select_file_btn.configure(state="normal")
            self.upload_btn.configure(state="normal")
            self.upload_btn.configure(text="🚀 Upload Project")

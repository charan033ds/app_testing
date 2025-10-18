# ✨ AI AutoUploader

An AI-powered desktop application that automatically analyzes your projects, generates professional descriptions, creates GitHub repositories, and posts to LinkedIn—all with minimal user interaction.

## 🎯 Features

- **AI-Powered Analysis**: Uses OpenAI GPT to analyze your project files and generate:
  - Creative project titles
  - Detailed project descriptions
  - Professional LinkedIn posts with hashtags
  - Clean GitHub repository names
  - Smart commit messages

- **Automated GitHub Integration**: 
  - Automatically creates GitHub repositories
  - Uploads files with AI-generated commit messages
  - Handles existing repositories gracefully

- **LinkedIn Auto-Posting**:
  - Posts AI-generated content to your LinkedIn profile
  - Includes relevant hashtags
  - Professional formatting

- **Modern UI**:
  - Dark-themed CustomTkinter interface
  - Real-time progress logging
  - Editable AI-generated content
  - Smooth animations and transitions

## 📋 Prerequisites

- Python 3.11+
- OpenAI API key
- GitHub Personal Access Token
- LinkedIn Access Token (optional)
- GitHub username

## 🚀 Setup Instructions

### 1. Get Your API Keys

#### OpenAI API Key
1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key (you won't see it again!)

#### GitHub Personal Access Token
1. Go to [GitHub Settings > Developer Settings > Personal Access Tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Give it a name (e.g., "AutoUploader")
4. Select scopes: `repo` (full control of private repositories)
5. Click "Generate token"
6. Copy the token immediately

#### LinkedIn Access Token (Optional)
1. Go to [LinkedIn Developers](https://www.linkedin.com/developers/)
2. Create a new app
3. Request access to required permissions (w_member_social)
4. Generate an access token
5. Note: LinkedIn API access requires approval for posting

### 2. Configure Environment Variables

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your credentials:
   ```env
   OPENAI_API_KEY=sk-...your-key-here
   GITHUB_TOKEN=ghp_...your-token-here
   GITHUB_USERNAME=your-github-username
   LINKEDIN_ACCESS_TOKEN=your-linkedin-token-here
   ```

### 3. Install Dependencies

Dependencies are already installed in this Replit environment. If running locally:

```bash
pip install customtkinter openai requests python-dotenv Pillow
```

### 4. Run the Application

```bash
python main.py
```

## 📖 How to Use

1. **Launch the App**: Run `python main.py`

2. **Select a File**: 
   - Click "📁 Select File"
   - Choose any project file (Python, JavaScript, etc.)

3. **AI Analysis** (Automatic):
   - The app will automatically analyze your file
   - AI generates title, description, repo name, and LinkedIn post
   - All fields are editable if you want to customize

4. **Review & Edit**:
   - Review the AI-generated content
   - Edit any field as needed
   - Fields are pre-filled but fully editable

5. **Upload**:
   - Click "🚀 Upload Project"
   - Watch the progress in the activity log
   - The app will:
     - Create a GitHub repository
     - Upload your file
     - Post to LinkedIn (if configured)

## 🛠️ Troubleshooting

### "OpenAI API Error"
- Check that your `OPENAI_API_KEY` is correct in `.env`
- Ensure you have credits in your OpenAI account
- Verify the API key hasn't been revoked

### "GitHub repo creation failed"
- Verify your `GITHUB_TOKEN` has `repo` scope
- Check that `GITHUB_USERNAME` is correct
- Ensure the repo name doesn't already exist

### "LinkedIn posting failed"
- LinkedIn API requires app approval for posting
- Verify your `LINKEDIN_ACCESS_TOKEN` is valid
- Check that your LinkedIn app has required permissions

### "File read error"
- Ensure the file is readable and not corrupted
- Try a different file encoding
- Check file permissions

## 🎨 Customization

The app uses CustomTkinter's dark theme by default. To customize:

- **Theme**: Edit `main.py` - change `ctk.set_appearance_mode("dark")` to `"light"` or `"system"`
- **Colors**: Edit `src/ui/app_window.py` - modify color values in the UI setup
- **AI Model**: Edit `src/api/openai_handler.py` - change `model="gpt-4o-mini"` to other models

## 📝 Notes

- The app analyzes only the selected file (not entire folders yet)
- File content is limited to first 3000 characters for AI analysis
- GitHub repos are created as public by default
- LinkedIn posting requires proper API app approval

## 🔒 Security

- Never commit your `.env` file to version control
- Keep your API keys secure and rotate them regularly
- The `.gitignore` file is configured to exclude `.env`

## 📄 License

This project is open source and available for personal and commercial use.

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests!

---

**Made with ❤️ using Python, CustomTkinter, and AI**

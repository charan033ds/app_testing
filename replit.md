# AI AutoUploader

## Overview
An AI-powered desktop application built with Python and CustomTkinter that automates project uploads to GitHub and LinkedIn. The app uses OpenAI GPT to analyze project files and generate professional descriptions, titles, and social media content with minimal user interaction.

## Current State
✅ **MVP Complete** - All core features implemented and tested
- Desktop GUI with modern dark theme
- OpenAI integration for AI-powered analysis
- GitHub API integration for repo creation and file uploads
- LinkedIn API integration for auto-posting
- Comprehensive error handling and user feedback

## Recent Changes
- **2025-10-18**: Initial project setup
  - Created CustomTkinter desktop UI with dark theme
  - Implemented OpenAI handler for project analysis
  - Built GitHub API integration for repo management
  - Added LinkedIn API integration for auto-posting
  - Created comprehensive README with setup instructions
  - Configured VNC workflow for desktop app display

## Project Architecture

### Structure
```
.
├── main.py                      # Application entry point
├── src/
│   ├── ui/
│   │   └── app_window.py       # Main CustomTkinter UI window
│   ├── api/
│   │   ├── openai_handler.py   # OpenAI GPT integration
│   │   ├── github_handler.py   # GitHub REST API handler
│   │   └── linkedin_handler.py # LinkedIn API handler
│   └── utils/
│       └── file_analyzer.py    # File reading and analysis utilities
├── .env.example                # Environment variable template
├── .gitignore                 # Git ignore configuration
└── README.md                  # Setup and usage documentation
```

### Key Technologies
- **Python 3.11**: Core language
- **CustomTkinter**: Modern GUI framework with dark theme
- **OpenAI API**: GPT-4o-mini for project analysis and content generation
- **GitHub REST API**: Repository creation and file uploads
- **LinkedIn API**: Automated social media posting

### Dependencies
- customtkinter: Modern UI components
- openai: OpenAI API client
- requests: HTTP client for API calls
- python-dotenv: Environment variable management
- Pillow: Image handling for UI

## Environment Variables
The application requires API credentials stored in `.env`:
- `OPENAI_API_KEY`: OpenAI API key for GPT analysis
- `GITHUB_TOKEN`: GitHub personal access token with repo scope
- `GITHUB_USERNAME`: GitHub username for repo creation
- `LINKEDIN_ACCESS_TOKEN`: LinkedIn API access token (optional)

Copy `.env.example` to `.env` and fill in your credentials.

## How to Use
1. Run the app: The workflow starts automatically
2. Click "Select File" to choose a project file
3. AI automatically analyzes and fills in all fields
4. Review and edit generated content if needed
5. Click "Upload Project" to create repo and post to LinkedIn
6. Monitor progress in the activity log

## User Preferences
- **Automation Level**: 95% automated - user only selects file and confirms upload
- **UI Theme**: Dark mode with modern styling
- **Error Handling**: User-friendly messages for all API errors

## Technical Notes
- VNC display required for GUI (configured in workflow)
- File content limited to 3000 characters for AI analysis
- GitHub repos created as public by default
- LinkedIn posting requires proper API app approval
- All API handlers include graceful error handling

## Future Enhancements
- Add project history dashboard
- Implement batch upload for multiple files
- Add customizable AI prompt templates
- Create settings panel for API key management
- Add preview mode for generated content

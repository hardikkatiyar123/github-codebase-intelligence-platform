# GitHub Codebase Intelligence Platform

A full-stack application that analyzes public GitHub repositories and allows users to ask natural language questions about the codebase.

## Tech Stack
- **Backend**: Python 3.x, FastAPI, Uvicorn, OpenAI API, GitPython
- **Frontend**: Next.js 14 (App Router), React, TypeScript, Tailwind CSS, Lucide React

## Features
- **Repository Analysis**: Automatically clone and analyze GitHub repositories.
- **Tech Stack Detection**: Identifies languages and frameworks from config files (e.g., `package.json`, `requirements.txt`).
- **Entry Point Detection**: Finds common application entry points (`main.py`, `index.js`, etc.).
- **Architecture Overview**: Uses OpenAI to generate a concise summary of the codebase architecture and purpose.
- **Repository Chat**: Interactive chat interface to ask questions about the analyzed codebase using LLM context.

## Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js 18+
- OpenAI API Key
- Git installed on system

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment variables:
   Copy `.env.example` to `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```
5. Run the server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```

## Usage
1. Open [http://localhost:3000](http://localhost:3000) in your browser.
2. Enter a public GitHub repository URL (e.g., `https://github.com/fastapi/fastapi`).
3. Wait for the analysis to complete.
4. Review the dashboard and ask questions in the chat panel!

## API Documentation
Once the backend is running, you can access the interactive API docs at [http://localhost:8000/docs](http://localhost:8000/docs).

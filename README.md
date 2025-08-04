# Summarise Video with Gemini LLM

This project automatically converts a local demonstration video into a structured, detailed Standard Operating Procedure (SOP) document. It is designed for long videos (e.g., 1-hour demos).

## ⚠️ Important Notes
- **Long Video Support:**
  - You **must** use Gemini 1.5 Pro or Gemini 1.5 Flash for long video summarization.
  - **Gemini 2.0** currently has a token length limit (1048575), which is not suitable for long video summarization.

## Environment Setup
It is highly recommended to use [uv](https://github.com/astral-sh/uv) for dependency management. It is fast and compatible.

### 1. Install uv
If you don't have uv, install it first (requires Python 3.8+):
```bash
pip install uv
```

### 2. Create a Virtual Environment
```bash
uv venv
```

### 3. Install Dependencies
```bash
uv add google-generativeai
```

## Usage
1. **Set API Key**
   - Set the `GEMINI_API_KEY` (or `GOOGLE_API_KEY`) environment variable.
   - You can export it in your shell or set it in a `.env` file:
     ```bash
     export GEMINI_API_KEY=your_api_key_here
     ```

2. **Run the Main Program**
   ```bash
   .venv/bin/python3 main.py
   ```
   Enter the path to your local video file when prompted.

3. **Output**
   - The program will upload the video, call Gemini LLM, and generate a structured SOP. The summary will be saved as `output.md`.

## Dependencies
- google-generativeai
- uv (recommended for dependency management)

## Notes
- Only local video files are supported.
- Video upload and processing speed depends on your network and the Gemini API.
- Output is in Markdown format for easy editing and sharing.

---
If you encounter issues, please check your API key, dependency installation, and network connection first. 
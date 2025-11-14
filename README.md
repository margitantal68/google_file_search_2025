# Google File Search Project

## Overview
This project utilizes the Gemini API to create a file search system that allows users to query documents and retrieve relevant information. It is designed to work with various document formats and provides a simple interface for interaction.

## Features
- **File Upload**: Upload documents to the search store.
- **Query System**: Ask questions and receive grounded responses based on the uploaded documents.
- **Environment Configuration**: Uses environment variables for sensitive information like API keys.

## Requirements
- Python 3.x
- Required libraries:
  - `google_genai`
  - `dotenv`

## Setup
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd google_file_search_2025
   ```

2. Create a `.env` file based on the `.env.example`:
   ```bash
   cp .env.example .env
   ```

3. Add your Gemini API key to the `.env` file:
   ```
   GEMINI_API_KEY=YOUR_API_KEY_HERE
   ```

4. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

- Create a virtual environment (optional but recommended):
```bash
python -m venv .venv
source .venv/bin/activate  
# On Windows use `.venv\Scripts\activate`
```

- Run the main application:
```bash
python main.py
```

Follow the prompts to upload documents and ask questions.

## Data Files
- `data/topics.txt`: Provides detailed information about various topics.
- `data/cs_qa.csv`: Contains questions and answers related to the Clearservice company.


## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgements

- [Gemini API](https://ai.google.dev/gemini-api/docs/file-search)
- [Build Managed RAG from Scratch with Gemini API File Search](https://www.youtube.com/watch?v=bkMTTOLFV4c)
# Resume Screening Agent (Streamlit)

This project implements a simple Resume Screening Agent using Streamlit, sentence-transformers, and basic NLP.

## Quickstart

1. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate    # on Linux/Mac
   venv\Scripts\activate     # on Windows
   ```

2. Install requirements:
   ```
   pip install -r requirements.txt
   ```

3. Download spaCy model:
   ```
   python -m spacy download en_core_web_sm
   ```

4. Run the app:
   ```
   streamlit run app.py
   ```

## Files
- `app.py` - Streamlit application
- `resume_parser.py` - Resume parsing utilities
- `matcher.py` - Embedding and ranking logic
- `requirements.txt` - Python dependencies
- `README.md` - This file

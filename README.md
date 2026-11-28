# CodeAlpha_LanguageTranslationTool
**CodeAlpha AI Internship - Task 1: Language Translation Tool**

## Features
- Simple UI: enter text, choose source (or auto-detect) and target language
- Uses the Google Translate service through `deep-translator` (no API key needed)
- Clear translated output with a **copy button**
- **Text-to-speech** for the translated text (gTTS)

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```
An internet connection is required.

## How it works
1. User enters text and picks languages.
2. Text is sent to the translation API via `GoogleTranslator(source, target).translate(text)`.
3. The response is displayed; the user can copy it or listen to it.

## Run on Google Colab (no installation needed)
1. Go to https://colab.research.google.com and choose **File -> Upload notebook**, then select `Language_Translation_Tool.ipynb`
   (or open it from this GitHub repo using the Colab "Open from GitHub" option).
2. Click **Runtime -> Run all**.
3. Run all cells, then use the widgets that appear under the last cell.

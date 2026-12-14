# Language Translation Tool

A web app that translates text between languages, built with Streamlit and Argos Translate. Translation runs fully offline once the language models are downloaded, so there are no API keys and no rate limits.

Built as part of the CodeAlpha Artificial Intelligence internship (Task 1: Language Translation Tool).

## Features

- Text input with source and target language selection
- Automatic source language detection, restricted to the installed languages
- Offline translation using Argos Translate
- Multi-line input support
- Copy button on the translated output

## Tech Stack

- Python
- Streamlit (user interface)
- Argos Translate (offline neural machine translation)
- langdetect (source language detection)
- uv (package and environment management)

## Project Structure

```
CodeAlpha_LanguageTranslationTool/
    app.py              Streamlit application
    setup_models.py     One-time script that downloads the language models
    pyproject.toml      Project dependencies
    uv.lock             Locked dependency versions
```

## Setup

Requires Python and [uv](https://docs.astral.sh/uv/).

1. Clone the repository and install dependencies:

```powershell
git clone https://github.com/pradyumna-kushtagi/CodeAlpha_LanguageTranslationTool.git
cd CodeAlpha_LanguageTranslationTool
uv sync
```

2. Download the language models (one time, needs internet):

```powershell
uv run python setup_models.py
```

3. Run the app:

```powershell
uv run streamlit run app.py
```

The app opens at http://localhost:8501.

## Supported Languages

English, Hindi, French, German, Spanish, and Japanese by default. Any pair works through English, for example Hindi to French.

To add more languages, edit the `LANGUAGES` list in `setup_models.py` and run the setup script again. Argos Translate supports a limited set of languages, and the script prints any code that is not available.

## How It Works

1. The user enters text and selects the source and target languages.
2. If the source is set to Auto Detect, langdetect picks the most likely language among the installed ones.
3. Argos Translate translates the text line by line using the downloaded models.
4. The result is shown in a box with a copy icon.

## Notes

- The language models are stored in the local Argos data directory, not in this repository, so `setup_models.py` must be run once on each machine.
- Auto Detect can be unreliable on very short text. Select the source language manually for best results.
- Translation quality is that of the open-source Argos models and may differ from large commercial services.
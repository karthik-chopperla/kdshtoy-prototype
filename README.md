# KDSH 2026 Prototype: Story-Backstory Consistency Checker
## Overview
This is a **minimal working prototype** for the Kharagpur Data Science Hackathon (KDSH) 2026.
- **Goal:** Check if a character backstory is consistent with a story.
- **Approach:** TF-IDF + cosine similarity (lexical baseline).
- **Input:** Two text files:
  - `story.txt` — the story text
  - `backstory.txt` — the backstory text
- **Output:** `1` if consistent, `0` if contradictory.
This prototype is **for experimentation only** and demonstrates a simple NLP baseline.  
---
## Folder Structure
kdshtoy/
├── venv/ # Virtual environment (ignored in Git)
├── prototype.py # Main Python script
├── story.txt # Example story text
├── backstory.txt # Example backstory text
├── README.md # This file
└── .gitignore # Ignore venv and pycache
yaml
---
## Requirements
- Python 3.9+
- Libraries:
  - scikit-learn
  - numpy
Install dependencies:
pip install scikit-learn numpy
Setup Instructions (VS Code + GitHub)
Create a virtual environment
python -m venv venv
Activate the virtual environment
venv\Scripts\Activate
macOS / Linux:
source venv/bin/activate
Install dependencies
pip install scikit-learn numpy
Git setup (optional for GitHub)
bash
git init
echo "venv/" > .gitignore
git add .
git commit -m "Initial commit: KDSH prototype"
git remote add origin https://github.com/<username>/kdshtoy-prototype.git
git branch -M main
git push -u origin main
Replace <username> with your GitHub username.
Usage
Place your story and backstory in story.txt and backstory.txt.
Run the prototype:
bash
Copy code
venv\Scripts\python.exe prototype.py
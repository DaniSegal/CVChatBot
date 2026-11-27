"""
Loads the two background files and builds the Actor system prompt.

Same job as twin/context.py in the course:
read the files once, put them inside the system prompt, and give the result to app.py.
"""

import os

from prompts import build_actor_system_prompt

# The folder of this file, so the data folder is found from any working folder.
PROJECT_FOLDER = os.path.dirname(os.path.abspath(__file__))
DATA_FOLDER = os.path.join(PROJECT_FOLDER, "data")


def read_text_file(file_name: str) -> str:
    """Read one file from the data folder and return its text."""
    file_path = os.path.join(DATA_FOLDER, file_name)
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


linkedin = read_text_file("linkedin_profile.txt")
summary = read_text_file("personal_summary.txt")

ACTOR_SYSTEM_PROMPT = build_actor_system_prompt(linkedin, summary)

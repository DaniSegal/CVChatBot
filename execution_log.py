"""
The execution log (Part C - "יומן ביצוע"). Saved as a JSON file: logs/execution_log.json

For every question we save:
- scenario_id, question, end_state (approved / attempts_exhausted / technical_error),
  error (the reason, only on a technical error) and shown_to_user (the text the user saw).
- test_setup: only in the scenario tests, a note that explains what the test changed.
For every attempt we save:
- attempt_number, candidate_answer, critic_decision and feedback.

This is also the separate review log from Part A: rejected drafts and feedback are kept here,
and are never shown in the chat.
"""

import json
import os
from datetime import datetime

PROJECT_FOLDER = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(PROJECT_FOLDER, "logs", "execution_log.json")

# How the handling of a question ended (end_state).
END_APPROVED = "approved"
END_ATTEMPTS_EXHAUSTED = "attempts_exhausted"
END_TECHNICAL_ERROR = "technical_error"

# What the Critic decided about one attempt (critic_decision).
DECISION_ACCEPTED = "accepted"
DECISION_REJECTED = "rejected"
DECISION_NOT_COMPLETED = "evaluation_not_completed"


def set_log_file(file_path: str) -> None:
    """Write the next records to a different file. Used by the scenario tests (Part D)."""
    global LOG_FILE
    LOG_FILE = file_path


def start_question_record(scenario_id: str, question: str, test_setup=None) -> dict:
    """Create a new, empty record for one user question. test_setup is a note, only for tests."""
    return {
        "scenario_id": scenario_id,
        "question": question,
        "test_setup": test_setup,
        "time": datetime.now().isoformat(timespec="seconds"),
        "end_state": None,
        "error": None,
        "shown_to_user": None,
        "attempts": [],
    }


def add_attempt(record: dict, attempt_number: int, candidate_answer, critic_decision: str, feedback) -> None:
    """Add one attempt to the record. On a technical error, candidate_answer or feedback can be None."""
    record["attempts"].append({
        "attempt_number": attempt_number,
        "candidate_answer": candidate_answer,
        "critic_decision": critic_decision,
        "feedback": feedback,
    })


def finish_question_record(record: dict, end_state: str, shown_to_user: str, error=None) -> None:
    """Write how the question ended, and save the record to the log file."""
    record["end_state"] = end_state
    record["shown_to_user"] = shown_to_user
    record["error"] = error
    save_record(record)


def read_all_records() -> list:
    """Return all the records that are already in the log file (an empty list if there is no file yet)."""
    if not os.path.exists(LOG_FILE):
        return []
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_record(record: dict) -> None:
    """Add one record to the end of the log file."""
    records = read_all_records()
    records.append(record)
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        # ensure_ascii=False keeps the Hebrew readable in the file.
        json.dump(records, file, ensure_ascii=False, indent=2)

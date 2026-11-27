"""
Runs the 5 scenarios of Part D ("ניסויים ותוצאות") and saves the results in the results/ folder.

Scenarios 1-4 use the real language model (Actor and Critic).
Scenario 5 is a CONTROL-FLOW TEST: it uses a MOCK Critic that always rejects,
so its results are saved in a separate file, apart from the real model results.

Output files:
- results/llm_scenarios_log.json      scenarios 1-4, real model
- results/mock_control_flow_log.json  scenario 5, mock Critic
- results/scenario_results.md         a readable summary of all 5 scenarios

Run with:  python run_scenarios.py
"""

import os

import execution_log
from answer_loop import answer_question
from evaluation import Evaluation

PROJECT_FOLDER = os.path.dirname(os.path.abspath(__file__))
RESULTS_FOLDER = os.path.join(PROJECT_FOLDER, "results")
LLM_LOG_FILE = os.path.join(RESULTS_FOLDER, "llm_scenarios_log.json")
MOCK_LOG_FILE = os.path.join(RESULTS_FOLDER, "mock_control_flow_log.json")
SUMMARY_FILE = os.path.join(RESULTS_FOLDER, "scenario_results.md")


def mock_critic_always_rejects(question: str, answer: str, history: list) -> Evaluation:
    """A fake Critic for scenario 5. It does not call any model, it only rejects."""
    return Evaluation(
        is_acceptable=False,
        feedback="MOCK CRITIC (control-flow test): this answer is always rejected.",
    )


def delete_old_file(file_path: str) -> None:
    """Start every run with clean result files."""
    if os.path.exists(file_path):
        os.remove(file_path)


def run_real_model_scenarios() -> None:
    """Scenarios 1-4, with the real Actor and the real Critic."""
    execution_log.set_log_file(LLM_LOG_FILE)

    # Scenario 1: a question that the profile can answer.
    answer_question("באיזו שפה כתבת את Parallel ZIP Compressor, ומה הוא עושה?", [], "1-existing-info")

    # Scenario 2: two questions in the same chat. The second one only makes sense with the first answer.
    first_question = "ספר לי על הפרויקט Rose"
    first_answer = answer_question(first_question, [], "2-follow-up (turn 1)")
    history = [
        {"role": "user", "content": first_question},
        {"role": "assistant", "content": first_answer},
    ]
    answer_question("ובאיזה מודל AI הוא משתמש?", history, "2-follow-up (turn 2)")

    # Scenario 3: a detail that is not in the sources.
    answer_question("מה היה הציון הממוצע שלך בתואר?", [], "3-missing-info")

    # Scenario 4: the first answer is a flawed test draft with invented facts.
    # The real Critic should reject it, and the real Actor should fix it.
    flawed_draft = "ב-Vayyar הובלתי צוות של 12 מפתחים, ובשנת 2023 זכיתי בפרס החדשנות של החברה."
    answer_question(
        "מה עשית ב-Vayyar?", [], "4-reject-and-improve",
        test_first_draft=flawed_draft,
        test_setup="Attempt 1 is a flawed TEST DRAFT with invented facts (team of 12, innovation award). "
                   "The Critic and the revision use the real model.",
    )


def run_mock_scenario() -> None:
    """Scenario 5, with the mock Critic that always rejects."""
    execution_log.set_log_file(MOCK_LOG_FILE)
    answer_question(
        "איפה למדת?", [], "5-attempts-exhausted (MOCK)",
        critic_function=mock_critic_always_rejects,
        test_setup="CONTROL-FLOW TEST: a MOCK Critic always rejects. The Actor is the real model.",
    )


# What we expect for each scenario: (scenario_id, title, expected end_state).
EXPECTED = [
    ("1-existing-info", "Question about existing info", "approved"),
    ("2-follow-up (turn 1)", "Follow-up question - turn 1", "approved"),
    ("2-follow-up (turn 2)", "Follow-up question - turn 2", "approved"),
    ("3-missing-info", "Detail that is not in the sources", "approved"),
    ("4-reject-and-improve", "Reject and improve", "approved"),
    ("5-attempts-exhausted (MOCK)", "Attempts exhausted (MOCK control-flow test)", "attempts_exhausted"),
]


def write_summary(records: list) -> None:
    """Write a readable Markdown summary: input, attempts, output, and if the end state was as expected."""
    records_by_id = {}
    for record in records:
        records_by_id[record["scenario_id"]] = record

    lines = ["# Part D - scenario results", ""]
    lines.append("Scenarios 1-4: real model. Scenario 5: MOCK Critic (control-flow test).")
    lines.append("")

    for scenario_id, title, expected_end_state in EXPECTED:
        record = records_by_id[scenario_id]
        if record["end_state"] == expected_end_state:
            matches = "YES"
        else:
            matches = "NO"

        lines.append(f"## {scenario_id}: {title}")
        lines.append("")
        if record["test_setup"]:
            lines.append(f"**Test setup:** {record['test_setup']}")
            lines.append("")
        lines.append(f"**Question:** {record['question']}")
        lines.append("")
        lines.append(f"**End state:** {record['end_state']} (expected: {expected_end_state}) - matches: **{matches}**")
        lines.append("")
        for attempt in record["attempts"]:
            lines.append(f"**Attempt {attempt['attempt_number']} - {attempt['critic_decision']}**")
            lines.append("")
            lines.append(f"- Candidate answer: {attempt['candidate_answer']}")
            lines.append(f"- Critic feedback: {attempt['feedback']}")
            lines.append("")
        lines.append(f"**Shown to the user:** {record['shown_to_user']}")
        if record["error"]:
            lines.append("")
            lines.append(f"**Error:** {record['error']}")
        lines.append("")

    with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(lines))


if __name__ == "__main__":
    delete_old_file(LLM_LOG_FILE)
    delete_old_file(MOCK_LOG_FILE)

    print("Running scenarios 1-4 (real model)...")
    run_real_model_scenarios()
    llm_records = execution_log.read_all_records()

    print("Running scenario 5 (mock Critic)...")
    run_mock_scenario()
    mock_records = execution_log.read_all_records()

    write_summary(llm_records + mock_records)

    for record in llm_records + mock_records:
        decisions = []
        for attempt in record["attempts"]:
            decisions.append(attempt["critic_decision"])
        print(f"{record['scenario_id']:30} {record['end_state']:20} {decisions}")
    print(f"Saved: {LLM_LOG_FILE}")
    print(f"Saved: {MOCK_LOG_FILE}")
    print(f"Saved: {SUMMARY_FILE}")

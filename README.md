# CVChatBot

A personal chat that answers questions about Daniel Segal, in Hebrew, based only on two background files.
Every answer is written by an **Actor**, checked by a **Critic**, and corrected in a loop before it is shown.

AI Systems course - Assignment 1 (Dr. Paul Abrahami): a personal chat with an answer evaluator and an improvement loop.

![Architecture diagram](docs/architecture_diagram.svg)

## How it works

1. The visitor asks a question in the Gradio chat.
2. The **Actor** writes an answer from the background files, the chat history and the question.
3. The **Critic** checks the answer against the sources (criteria A-D) and returns structured output.
4. **Pydantic** validates the output as an `Evaluation` (`is_acceptable: bool`, `feedback: str`).
5. `is_acceptable = true` -> the answer is shown. `false` -> the rejected answer and the feedback go back
   to the Actor for a new attempt. At most **3 attempts** per question.
6. Every question ends in one of 3 states: `approved`, `attempts_exhausted` or `technical_error`.
   Every attempt is saved in the execution log.

## Models and settings

| Setting | Value | Where |
|---|---|---|
| Actor model | `gpt-5.4-mini` (OpenAI) | `actor.py` - `ACTOR_MODEL_NAME` |
| Critic model | `gpt-5.4-mini` (OpenAI), a separate call with separate prompts | `critic.py` - `CRITIC_MODEL_NAME` |
| Structured output | `openai.chat.completions.parse(response_format=Evaluation)` | `critic.py` |
| Temperature and other model parameters | OpenAI defaults (not set) | |
| Attempts per question | 3, including the first answer | `answer_loop.py` - `MAX_ATTEMPTS` |

## Requirements

- Python **3.12**
- An OpenAI API key

## Setup

From the project folder. Create the environment with Python 3.12 explicitly,
because plain `python` may be a different version.

Windows (PowerShell):

```bash
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Or with [uv](https://docs.astral.sh/uv/), which downloads Python 3.12 if needed:

```bash
uv venv --python 3.12 .venv
uv pip install -r requirements.txt
```

All the commands below assume the environment is active.

### Environment variables

Copy `.env.example` to a new file named `.env`, and put your key after the `=` sign:

```
OPENAI_API_KEY=sk-...
```

The `.env` file is ignored by git and must never be submitted.

## Run the chat

```bash
python app.py
```

The chat opens in the browser at http://127.0.0.1:7860.
Every question is also saved in `logs/execution_log.json`, with all drafts, Critic decisions and feedback.

## Run the tests (the 5 scenarios of Part D)

```bash
python run_scenarios.py
```

This calls the real model (a few cents) and writes:

| File | Content |
|---|---|
| `results/llm_scenarios_log.json` | Scenarios 1-4, real Actor and Critic |
| `results/mock_control_flow_log.json` | Scenario 5, a **MOCK Critic** that always rejects (control-flow test) |
| `results/scenario_results.md` | A readable summary: input, every attempt, the text shown, and if it matched the expectation |

Scenario 4 injects a flawed test draft (with invented facts) as the first answer.
The Critic and the corrected answer that follow use the real model.

## Project structure

```
app.py                 Gradio chat page (entry point)
styles.py              CSS of the chat page
answer_loop.py         The generate - evaluate - revise loop (max 3 attempts, 3 exits)
actor.py               Actor: writes the answer (OpenAI call)
critic.py              Critic: checks the answer (OpenAI call + structured output)
evaluation.py          Evaluation - the Pydantic model of the Critic result
prompts.py             All prompts: Actor, Critic system + user message, revision text
context.py             Loads the background files and builds the Actor system prompt
execution_log.py       Writes the execution log (JSON)
run_scenarios.py       Runs the 5 scenarios of Part D
data/                  Background files: linkedin_profile.txt, personal_summary.txt
assets/                Profile photo for the chat page
docs/                  Architecture diagram
results/               Scenario logs and summary (Part D)
logs/                  Execution log of the chat (created when the chat runs)
```

## Notes on the background files

- The profile is **real** (not a sample profile). The LinkedIn file was copied from a LinkedIn PDF export;
  the email address was removed on purpose.
- `personal_summary.txt` is longer than half a page on purpose, to give enough detail for questions about
  the current role and the projects.
- The files are in English and the chat answers in Hebrew. The Critic is told to accept a Hebrew
  translation or rewording that keeps the same meaning.

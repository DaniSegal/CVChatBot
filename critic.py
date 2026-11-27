"""
The Critic: a separate model call that checks one answer written by the Actor.

Part B of the assignment:
- Sends the Critic system prompt (the rules) and the Critic user message (the material to check).
- Asks the model for structured output in the shape of the Evaluation model.
- Pydantic validates the output. The decision comes only from the validated is_acceptable field.
- If the model call fails, or the output is not a valid Evaluation, we raise CriticError.
  This is a technical error. It is never treated as an approval.

The Critic only checks and returns the result. What to do with the result is decided in Part C.
"""

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError
from pydantic import ValidationError

from context import linkedin, summary
from evaluation import Evaluation
from prompts import build_critic_system_prompt, build_critic_user_message

load_dotenv(override=True)

CRITIC_MODEL_NAME = "gpt-5.4-mini"

openai = OpenAI()


class CriticError(Exception):
    """A technical error: the evaluation did not complete, so there is no decision about the answer."""


def ask_critic(question: str, answer: str, history: list) -> Evaluation:
    """
    Check one answer and return a validated Evaluation.
    Raises CriticError if the evaluation could not be completed.
    """
    messages = [
        {"role": "system", "content": build_critic_system_prompt()},
        {"role": "user", "content": build_critic_user_message(linkedin, summary, history, question, answer)},
    ]

    try:
        # response_format=Evaluation: the model must answer in the Evaluation shape,
        # and the library validates the output with Pydantic.
        response = openai.chat.completions.parse(
            model=CRITIC_MODEL_NAME,
            messages=messages,
            response_format=Evaluation,
        )
    except OpenAIError as error:
        raise CriticError(f"The call to the Critic model failed: {error}")
    except ValidationError as error:
        raise CriticError(f"The Critic output does not match the Evaluation model: {error}")

    evaluation = response.choices[0].message.parsed

    # parsed is empty when the model refused to answer, so there is no evaluation to use.
    if evaluation is None:
        raise CriticError("The Critic model returned no evaluation (it refused or returned nothing).")

    return evaluation

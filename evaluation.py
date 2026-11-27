"""
The shape of the result that the Critic must return.

Pydantic checks that the Critic's output has both fields, with the right types.
If a field is missing or has a wrong type, Pydantic raises an error,
and we treat it as a technical error (never as an approval).

Used by the Critic (Part B) and by the generate-evaluate-revise loop (Part C).
"""

from pydantic import BaseModel, Field


class Evaluation(BaseModel):
    # The description text is sent to the model as part of the output format,
    # so it also tells the Critic what to write in each field.

    is_acceptable: bool = Field(
        description="True if the answer meets all the criteria. False if it does not."
    )

    feedback: str = Field(
        description=(
            "A short reason for the decision. "
            "If the answer is rejected: name the exact problem and say what to change to fix it."
        )
    )

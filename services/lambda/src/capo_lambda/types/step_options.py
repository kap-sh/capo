"""Generated from Smithy shape ``com.amazonaws.lambda#StepOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.duration_seconds


class StepOptions(TypedDict, closed=True):
    next_attempt_delay_seconds: NotRequired[
        "capo_lambda.types.duration_seconds.DurationSeconds"
    ]
    """<p>The delay in seconds before the next retry attempt.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StepOptions) -> dict:
    out: dict = {}
    if "next_attempt_delay_seconds" in value:
        out["NextAttemptDelaySeconds"] = value["next_attempt_delay_seconds"]
    return out

"""Generated from Smithy shape ``com.amazonaws.lambda#RetryDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.attempt_count
    import capo_lambda.types.duration_seconds


class RetryDetails(TypedDict, closed=True):
    current_attempt: "capo_lambda.types.attempt_count.AttemptCount"
    """<p>The current attempt number for this operation.</p>"""
    next_attempt_delay_seconds: NotRequired[
        "capo_lambda.types.duration_seconds.DurationSeconds"
    ]
    """<p>The delay before the next retry attempt, in seconds.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetryDetails:
    out: RetryDetails = {}  # type: ignore[typeddict-item]
    if data.get("CurrentAttempt") is not None:
        out["current_attempt"] = data["CurrentAttempt"]
    else:
        out["current_attempt"] = 0
    if data.get("NextAttemptDelaySeconds") is not None:
        out["next_attempt_delay_seconds"] = data["NextAttemptDelaySeconds"]
    return out

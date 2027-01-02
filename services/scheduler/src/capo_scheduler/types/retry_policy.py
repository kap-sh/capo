"""Generated from Smithy shape ``com.amazonaws.scheduler#RetryPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_scheduler.types.maximum_event_age_in_seconds
    import capo_scheduler.types.maximum_retry_attempts


class RetryPolicy(TypedDict, closed=True):
    maximum_event_age_in_seconds: NotRequired[
        "capo_scheduler.types.maximum_event_age_in_seconds.MaximumEventAgeInSeconds"
    ]
    """<p>The maximum amount of time, in seconds, to continue to make retry attempts.</p>"""
    maximum_retry_attempts: NotRequired[
        "capo_scheduler.types.maximum_retry_attempts.MaximumRetryAttempts"
    ]
    """<p>The maximum number of retry attempts to make before the request fails. Retry attempts with exponential backoff continue until either the maximum number of attempts is made or until the duration of the <code>MaximumEventAgeInSeconds</code> is reached.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RetryPolicy) -> dict:
    out: dict = {}
    if "maximum_event_age_in_seconds" in value:
        out["MaximumEventAgeInSeconds"] = value["maximum_event_age_in_seconds"]
    if "maximum_retry_attempts" in value:
        out["MaximumRetryAttempts"] = value["maximum_retry_attempts"]
    return out


def _deserialize_json(data: dict) -> RetryPolicy:
    out: RetryPolicy = {}  # type: ignore[typeddict-item]
    if data.get("MaximumEventAgeInSeconds") is not None:
        out["maximum_event_age_in_seconds"] = data["MaximumEventAgeInSeconds"]
    if data.get("MaximumRetryAttempts") is not None:
        out["maximum_retry_attempts"] = data["MaximumRetryAttempts"]
    return out

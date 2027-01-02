"""Generated from Smithy shape ``com.amazonaws.batch#ServiceJobTimeout``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.integer


class ServiceJobTimeout(TypedDict, closed=True):
    attempt_duration_seconds: NotRequired["capo_batch.types.integer.Integer"]
    """<p>The maximum duration in seconds that a service job attempt can run. After this time is reached, Batch terminates the service job attempt.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceJobTimeout) -> dict:
    out: dict = {}
    if "attempt_duration_seconds" in value:
        out["attemptDurationSeconds"] = value["attempt_duration_seconds"]
    return out


def _deserialize_json(data: dict) -> ServiceJobTimeout:
    out: ServiceJobTimeout = {}  # type: ignore[typeddict-item]
    if data.get("attemptDurationSeconds") is not None:
        out["attempt_duration_seconds"] = data["attemptDurationSeconds"]
    return out

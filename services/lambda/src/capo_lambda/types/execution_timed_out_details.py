"""Generated from Smithy shape ``com.amazonaws.lambda#ExecutionTimedOutDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.event_error


class ExecutionTimedOutDetails(TypedDict, closed=True):
    error: NotRequired["capo_lambda.types.event_error.EventError"]
    """<p>Details about the execution timeout.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExecutionTimedOutDetails:
    out: ExecutionTimedOutDetails = {}  # type: ignore[typeddict-item]
    if data.get("Error") is not None:
        import capo_lambda.types.event_error

        out["error"] = capo_lambda.types.event_error._deserialize_json(data["Error"])
    return out


def _redact_sensitive(value: ExecutionTimedOutDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "error" in value:
        import capo_lambda.types.event_error

        out["error"] = capo_lambda.types.event_error._redact_sensitive(value["error"])
    return out

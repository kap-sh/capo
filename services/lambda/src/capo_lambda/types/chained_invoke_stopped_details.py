"""Generated from Smithy shape ``com.amazonaws.lambda#ChainedInvokeStoppedDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_lambda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lambda.types.event_error


class ChainedInvokeStoppedDetails(TypedDict, closed=True):
    error: "capo_lambda.types.event_error.EventError"
    """<p>Details about why the chained invocation stopped.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChainedInvokeStoppedDetails:
    out: ChainedInvokeStoppedDetails = {}  # type: ignore[typeddict-item]
    if data.get("Error") is not None:
        import capo_lambda.types.event_error

        out["error"] = capo_lambda.types.event_error._deserialize_json(data["Error"])
    else:
        raise DeserializationError("ChainedInvokeStoppedDetails.error required")
    return out


def _redact_sensitive(value: ChainedInvokeStoppedDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "error" in value:
        import capo_lambda.types.event_error

        out["error"] = capo_lambda.types.event_error._redact_sensitive(value["error"])
    return out

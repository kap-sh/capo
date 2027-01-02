"""Generated from Smithy shape ``com.amazonaws.lambda#EventError``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.error_object
    import capo_lambda.types.truncated


class EventError(TypedDict, closed=True):
    payload: NotRequired["capo_lambda.types.error_object.ErrorObject"]
    """<p>The error payload.</p>"""
    truncated: NotRequired["capo_lambda.types.truncated.Truncated"]
    """<p>Indicates if the error payload was truncated due to size limits.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EventError:
    out: EventError = {}  # type: ignore[typeddict-item]
    if data.get("Payload") is not None:
        import capo_lambda.types.error_object

        out["payload"] = capo_lambda.types.error_object._deserialize_json(
            data["Payload"]
        )
    if data.get("Truncated") is not None:
        out["truncated"] = data["Truncated"]
    return out


def _redact_sensitive(value: EventError) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payload" in value:
        import capo_lambda.types.error_object

        out["payload"] = capo_lambda.types.error_object._redact_sensitive(
            value["payload"]
        )
    return out

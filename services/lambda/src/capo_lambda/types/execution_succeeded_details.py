"""Generated from Smithy shape ``com.amazonaws.lambda#ExecutionSucceededDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_lambda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lambda.types.event_result


class ExecutionSucceededDetails(TypedDict, closed=True):
    result: "capo_lambda.types.event_result.EventResult"
    """<p>The response payload from the successful operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExecutionSucceededDetails:
    out: ExecutionSucceededDetails = {}  # type: ignore[typeddict-item]
    if data.get("Result") is not None:
        import capo_lambda.types.event_result

        out["result"] = capo_lambda.types.event_result._deserialize_json(data["Result"])
    else:
        raise DeserializationError("ExecutionSucceededDetails.result required")
    return out


def _redact_sensitive(value: ExecutionSucceededDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "result" in value:
        import capo_lambda.types.event_result

        out["result"] = capo_lambda.types.event_result._redact_sensitive(
            value["result"]
        )
    return out

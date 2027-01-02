"""Generated from Smithy shape ``com.amazonaws.lambda#FunctionCodeLocationError``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.sensitive_string
    import capo_lambda.types.string


class FunctionCodeLocationError(TypedDict, closed=True):
    error_code: NotRequired["capo_lambda.types.string.String"]
    """<p>The error code that identifies why Lambda failed to retrieve the deployment package.</p>"""
    message: NotRequired["capo_lambda.types.sensitive_string.SensitiveString"]
    """<p>The human-readable message that describes why Lambda failed to retrieve the deployment package.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FunctionCodeLocationError:
    out: FunctionCodeLocationError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


def _redact_sensitive(value: FunctionCodeLocationError) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        out["message"] = "*** Sensitive Data Redacted ***"
    return out

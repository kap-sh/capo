"""Generated from Smithy shape ``com.amazonaws.frauddetector#BatchGetVariableError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.integer2
    import capo_frauddetector.types.string


class BatchGetVariableError(TypedDict, closed=True):
    name: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The error name. </p>"""
    code: "capo_frauddetector.types.integer2.Integer2"
    """<p>The error code. </p>"""
    message: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The error message.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetVariableError:
    out: BatchGetVariableError = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    else:
        out["code"] = 0
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out

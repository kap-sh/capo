"""Generated from Smithy shape ``com.amazonaws.codepipeline#ErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.code
    import capo_codepipeline.types.message


class ErrorDetails(TypedDict, closed=True):
    code: NotRequired["capo_codepipeline.types.code.Code"]
    """<p>The system ID or number code of the error.</p>"""
    message: NotRequired["capo_codepipeline.types.message.Message"]
    """<p>The text of the error message.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ErrorDetails:
    out: ErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ErrorDetails:
    out: ErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out

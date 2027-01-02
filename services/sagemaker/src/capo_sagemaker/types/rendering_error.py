"""Generated from Smithy shape ``com.amazonaws.sagemaker#RenderingError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string


class RenderingError(TypedDict, closed=True):
    code: NotRequired["capo_sagemaker.types.string.String"]
    """<p>A unique identifier for a specific class of errors.</p>"""
    message: NotRequired["capo_sagemaker.types.string.String"]
    """<p>A human-readable message describing the error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RenderingError:
    out: RenderingError = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out

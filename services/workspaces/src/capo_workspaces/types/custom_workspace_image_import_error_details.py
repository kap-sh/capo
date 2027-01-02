"""Generated from Smithy shape ``com.amazonaws.workspaces#CustomWorkspaceImageImportErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.error_code
    import capo_workspaces.types.image_error_message


class CustomWorkspaceImageImportErrorDetails(TypedDict, closed=True):
    error_code: NotRequired["capo_workspaces.types.error_code.ErrorCode"]
    """<p>The error code that is returned for the image import.</p>"""
    error_message: NotRequired[
        "capo_workspaces.types.image_error_message.ImageErrorMessage"
    ]
    """<p>The text of the error message that is returned for the image import.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CustomWorkspaceImageImportErrorDetails:
    out: CustomWorkspaceImageImportErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CustomWorkspaceImageImportErrorDetails:
    out: CustomWorkspaceImageImportErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out

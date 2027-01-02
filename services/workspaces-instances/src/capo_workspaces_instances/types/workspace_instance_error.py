"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#WorkspaceInstanceError``."""

from typing_extensions import NotRequired, TypedDict


class WorkspaceInstanceError(TypedDict, closed=True):
    error_code: NotRequired["str"]
    """<p>Unique error code for the WorkSpace Instance error.</p>"""
    error_message: NotRequired["str"]
    """<p>Detailed description of the WorkSpace Instance error.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> WorkspaceInstanceError:
    out: WorkspaceInstanceError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> WorkspaceInstanceError:
    out: WorkspaceInstanceError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out

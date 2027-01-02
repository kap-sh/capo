"""Generated from Smithy shape ``com.amazonaws.connect#AttachedFileError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.error_code
    import capo_connect.types.error_message
    import capo_connect.types.file_id


class AttachedFileError(TypedDict, closed=True):
    error_code: NotRequired["capo_connect.types.error_code.ErrorCode"]
    """<p> Status code describing the failure. </p>"""
    error_message: NotRequired["capo_connect.types.error_message.ErrorMessage"]
    """<p>Why the attached file couldn't be retrieved. </p>"""
    file_id: NotRequired["capo_connect.types.file_id.FileId"]
    """<p>The unique identifier of the attached file resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AttachedFileError:
    out: AttachedFileError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("FileId") is not None:
        out["file_id"] = data["FileId"]
    return out

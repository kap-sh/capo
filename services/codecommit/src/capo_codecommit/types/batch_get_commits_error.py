"""Generated from Smithy shape ``com.amazonaws.codecommit#BatchGetCommitsError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.error_code
    import capo_codecommit.types.error_message
    import capo_codecommit.types.object_id


class BatchGetCommitsError(TypedDict, closed=True):
    commit_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>A commit ID that either could not be found or was not in a valid format.</p>"""
    error_code: NotRequired["capo_codecommit.types.error_code.ErrorCode"]
    """<p>An error code that specifies whether the commit ID was not valid or not found.</p>"""
    error_message: NotRequired["capo_codecommit.types.error_message.ErrorMessage"]
    """<p>An error message that provides detail about why the commit ID either was not found or was not valid.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetCommitsError:
    out: BatchGetCommitsError = {}  # type: ignore[typeddict-item]
    if data.get("commitId") is not None:
        out["commit_id"] = data["commitId"]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out

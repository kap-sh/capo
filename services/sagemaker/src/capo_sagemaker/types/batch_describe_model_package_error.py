"""Generated from Smithy shape ``com.amazonaws.sagemaker#BatchDescribeModelPackageError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string


class BatchDescribeModelPackageError(TypedDict, closed=True):
    error_code: NotRequired["capo_sagemaker.types.string.String"]
    """<p/>"""
    error_response: NotRequired["capo_sagemaker.types.string.String"]
    """<p/>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDescribeModelPackageError:
    out: BatchDescribeModelPackageError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorResponse") is not None:
        out["error_response"] = data["ErrorResponse"]
    return out

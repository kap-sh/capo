"""Generated from Smithy shape ``com.amazonaws.finspacedata#GetWorkingLocationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.string_value_length1to63
    import capo_finspace_data.types.string_value_length1to1024


class GetWorkingLocationResponse(TypedDict, closed=True):
    s3_uri: NotRequired[
        "capo_finspace_data.types.string_value_length1to1024.stringValueLength1to1024"
    ]
    """<p>Returns the Amazon S3 URI for the working location.</p>"""
    s3_path: NotRequired[
        "capo_finspace_data.types.string_value_length1to1024.stringValueLength1to1024"
    ]
    """<p>Returns the Amazon S3 Path for the working location.</p>"""
    s3_bucket: NotRequired[
        "capo_finspace_data.types.string_value_length1to63.stringValueLength1to63"
    ]
    """<p>Returns the Amazon S3 bucket name for the working location.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWorkingLocationResponse:
    out: GetWorkingLocationResponse = {}  # type: ignore[typeddict-item]
    if data.get("s3Uri") is not None:
        out["s3_uri"] = data["s3Uri"]
    if data.get("s3Path") is not None:
        out["s3_path"] = data["s3Path"]
    if data.get("s3Bucket") is not None:
        out["s3_bucket"] = data["s3Bucket"]
    return out

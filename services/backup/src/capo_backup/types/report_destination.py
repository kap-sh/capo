"""Generated from Smithy shape ``com.amazonaws.backup#ReportDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.string
    import capo_backup.types.string_list


class ReportDestination(TypedDict, closed=True):
    s3_bucket_name: NotRequired["capo_backup.types.string.string"]
    """<p>The unique name of the Amazon S3 bucket that receives your reports.</p>"""
    s3_keys: NotRequired["capo_backup.types.string_list.stringList"]
    """<p>The object key that uniquely identifies your reports in your S3 bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReportDestination:
    out: ReportDestination = {}  # type: ignore[typeddict-item]
    if data.get("S3BucketName") is not None:
        out["s3_bucket_name"] = data["S3BucketName"]
    if data.get("S3Keys") is not None:
        import capo_backup.types.string_list

        out["s3_keys"] = capo_backup.types.string_list._deserialize_json(data["S3Keys"])
    return out

"""Generated from Smithy shape ``com.amazonaws.mgn#StartExportRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.s3_bucket_name
    import capo_mgn.types.s3_key
    import capo_mgn.types.tags_map


class StartExportRequest(TypedDict, closed=True):
    s3_bucket: "capo_mgn.types.s3_bucket_name.S3BucketName"
    """<p>Start export request s3 bucket.</p>"""
    s3_key: "capo_mgn.types.s3_key.S3Key"
    """<p>Start export request s3key.</p>"""
    s3_bucket_owner: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>Start export request s3 bucket owner.</p>"""
    tags: NotRequired["capo_mgn.types.tags_map.TagsMap"]
    """<p>Start export request tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartExportRequest) -> dict:
    out: dict = {}
    out["s3Bucket"] = value["s3_bucket"]
    out["s3Key"] = value["s3_key"]
    if "s3_bucket_owner" in value:
        out["s3BucketOwner"] = value["s3_bucket_owner"]
    if "tags" in value:
        import capo_mgn.types.tags_map

        out["tags"] = capo_mgn.types.tags_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: StartExportRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out

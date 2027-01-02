"""Generated from Smithy shape ``com.amazonaws.macie2#S3BucketDefinitionForJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of__string
    import capo_macie2.types.__string


class S3BucketDefinitionForJob(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the Amazon Web Services account that owns the buckets.</p>"""
    buckets: NotRequired["capo_macie2.types.__list_of__string.__listOf__string"]
    """<p>An array that lists the names of the buckets.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3BucketDefinitionForJob) -> dict:
    out: dict = {}
    if "account_id" in value:
        out["accountId"] = value["account_id"]
    if "buckets" in value:
        import capo_macie2.types.__list_of__string

        out["buckets"] = capo_macie2.types.__list_of__string._serialize_json(
            value["buckets"]
        )
    return out


def _deserialize_json(data: dict) -> S3BucketDefinitionForJob:
    out: S3BucketDefinitionForJob = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("buckets") is not None:
        import capo_macie2.types.__list_of__string

        out["buckets"] = capo_macie2.types.__list_of__string._deserialize_json(
            data["buckets"]
        )
    return out

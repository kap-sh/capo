"""Generated from Smithy shape ``com.amazonaws.macie2#BucketCountByEffectivePermission``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long


class BucketCountByEffectivePermission(TypedDict, closed=True):
    publicly_accessible: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets that allow the general public to have read or write access to the bucket.</p>"""
    publicly_readable: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets that allow the general public to have read access to the bucket.</p>"""
    publicly_writable: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets that allow the general public to have write access to the bucket.</p>"""
    unknown: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets that Amazon Macie wasn't able to evaluate permissions settings for. For example, the buckets' policies or a quota prevented Macie from retrieving the requisite data. Macie can't determine whether the buckets are publicly accessible.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BucketCountByEffectivePermission:
    out: BucketCountByEffectivePermission = {}  # type: ignore[typeddict-item]
    if data.get("publiclyAccessible") is not None:
        out["publicly_accessible"] = data["publiclyAccessible"]
    if data.get("publiclyReadable") is not None:
        out["publicly_readable"] = data["publiclyReadable"]
    if data.get("publiclyWritable") is not None:
        out["publicly_writable"] = data["publiclyWritable"]
    if data.get("unknown") is not None:
        out["unknown"] = data["unknown"]
    return out

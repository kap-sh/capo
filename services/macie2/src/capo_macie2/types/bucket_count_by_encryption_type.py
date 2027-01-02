"""Generated from Smithy shape ``com.amazonaws.macie2#BucketCountByEncryptionType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long


class BucketCountByEncryptionType(TypedDict, closed=True):
    kms_managed: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets whose default encryption settings are configured to encrypt new objects with an KMS key, either an Amazon Web Services managed key or a customer managed key. By default, these buckets encrypt new objects automatically using DSSE-KMS or SSE-KMS encryption.</p>"""
    s3_managed: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets whose default encryption settings are configured to encrypt new objects with an Amazon S3 managed key. By default, these buckets encrypt new objects automatically using SSE-S3 encryption.</p>"""
    unencrypted: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets that don't specify default server-side encryption behavior for new objects. Default encryption settings aren't configured for these buckets.</p>"""
    unknown: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets that Amazon Macie doesn't have current encryption metadata for. For example, the buckets' permissions settings or a quota prevented Macie from retrieving the default encryption settings for the buckets.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BucketCountByEncryptionType:
    out: BucketCountByEncryptionType = {}  # type: ignore[typeddict-item]
    if data.get("kmsManaged") is not None:
        out["kms_managed"] = data["kmsManaged"]
    if data.get("s3Managed") is not None:
        out["s3_managed"] = data["s3Managed"]
    if data.get("unencrypted") is not None:
        out["unencrypted"] = data["unencrypted"]
    if data.get("unknown") is not None:
        out["unknown"] = data["unknown"]
    return out

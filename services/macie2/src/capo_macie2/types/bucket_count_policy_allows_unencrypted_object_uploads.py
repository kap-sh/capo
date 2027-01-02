"""Generated from Smithy shape ``com.amazonaws.macie2#BucketCountPolicyAllowsUnencryptedObjectUploads``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long


class BucketCountPolicyAllowsUnencryptedObjectUploads(TypedDict, closed=True):
    allows_unencrypted_object_uploads: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets that don't have a bucket policy or have a bucket policy that doesn't require server-side encryption of new objects. If a bucket policy exists, the policy doesn't require PutObject requests to include a valid server-side encryption header: the x-amz-server-side-encryption header with a value of AES256 or aws:kms, or the x-amz-server-side-encryption-customer-algorithm header with a value of AES256.</p>"""
    denies_unencrypted_object_uploads: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets whose bucket policies require server-side encryption of new objects. PutObject requests for these buckets must include a valid server-side encryption header: the x-amz-server-side-encryption header with a value of AES256 or aws:kms, or the x-amz-server-side-encryption-customer-algorithm header with a value of AES256.</p>"""
    unknown: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of buckets that Amazon Macie wasn't able to evaluate server-side encryption requirements for. For example, the buckets' permissions settings or a quota prevented Macie from retrieving the requisite data. Macie can't determine whether bucket policies for the buckets require server-side encryption of new objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BucketCountPolicyAllowsUnencryptedObjectUploads:
    out: BucketCountPolicyAllowsUnencryptedObjectUploads = {}  # type: ignore[typeddict-item]
    if data.get("allowsUnencryptedObjectUploads") is not None:
        out["allows_unencrypted_object_uploads"] = data[
            "allowsUnencryptedObjectUploads"
        ]
    if data.get("deniesUnencryptedObjectUploads") is not None:
        out["denies_unencrypted_object_uploads"] = data[
            "deniesUnencryptedObjectUploads"
        ]
    if data.get("unknown") is not None:
        out["unknown"] = data["unknown"]
    return out

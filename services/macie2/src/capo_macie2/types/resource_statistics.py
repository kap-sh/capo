"""Generated from Smithy shape ``com.amazonaws.macie2#ResourceStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long


class ResourceStatistics(TypedDict, closed=True):
    total_bytes_classified: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total amount of data, in bytes, that Amazon Macie has analyzed in the bucket.</p>"""
    total_detections: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of occurrences of sensitive data that Amazon Macie has found in the bucket's objects. This includes occurrences that are currently suppressed by the sensitivity scoring settings for the bucket (totalDetectionsSuppressed).</p>"""
    total_detections_suppressed: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of occurrences of sensitive data that are currently suppressed by the sensitivity scoring settings for the bucket. These represent occurrences of sensitive data that Amazon Macie found in the bucket's objects, but the occurrences were manually suppressed. By default, suppressed occurrences are excluded from the bucket's sensitivity score.</p>"""
    total_items_classified: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of objects that Amazon Macie has analyzed in the bucket.</p>"""
    total_items_sensitive: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of the bucket's objects that Amazon Macie has found sensitive data in.</p>"""
    total_items_skipped: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of objects that Amazon Macie wasn't able to analyze in the bucket due to an object-level issue or error. For example, an object is a malformed file. This value includes objects that Macie wasn't able to analyze for reasons reported by other statistics in the ResourceStatistics object.</p>"""
    total_items_skipped_invalid_encryption: NotRequired[
        "capo_macie2.types.__long.__long"
    ]
    """<p>The total number of objects that Amazon Macie wasn't able to analyze in the bucket because the objects are encrypted with a key that Macie can't access. The objects use server-side encryption with customer-provided keys (SSE-C).</p>"""
    total_items_skipped_invalid_kms: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of objects that Amazon Macie wasn't able to analyze in the bucket because the objects are encrypted with KMS keys that were disabled, are scheduled for deletion, or were deleted.</p>"""
    total_items_skipped_permission_denied: NotRequired[
        "capo_macie2.types.__long.__long"
    ]
    """<p>The total number of objects that Amazon Macie wasn't able to analyze in the bucket due to the permissions settings for the objects or the permissions settings for the keys that were used to encrypt the objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceStatistics:
    out: ResourceStatistics = {}  # type: ignore[typeddict-item]
    if data.get("totalBytesClassified") is not None:
        out["total_bytes_classified"] = data["totalBytesClassified"]
    if data.get("totalDetections") is not None:
        out["total_detections"] = data["totalDetections"]
    if data.get("totalDetectionsSuppressed") is not None:
        out["total_detections_suppressed"] = data["totalDetectionsSuppressed"]
    if data.get("totalItemsClassified") is not None:
        out["total_items_classified"] = data["totalItemsClassified"]
    if data.get("totalItemsSensitive") is not None:
        out["total_items_sensitive"] = data["totalItemsSensitive"]
    if data.get("totalItemsSkipped") is not None:
        out["total_items_skipped"] = data["totalItemsSkipped"]
    if data.get("totalItemsSkippedInvalidEncryption") is not None:
        out["total_items_skipped_invalid_encryption"] = data[
            "totalItemsSkippedInvalidEncryption"
        ]
    if data.get("totalItemsSkippedInvalidKms") is not None:
        out["total_items_skipped_invalid_kms"] = data["totalItemsSkippedInvalidKms"]
    if data.get("totalItemsSkippedPermissionDenied") is not None:
        out["total_items_skipped_permission_denied"] = data[
            "totalItemsSkippedPermissionDenied"
        ]
    return out

"""Generated from Smithy shape ``com.amazonaws.guardduty#S3BucketDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.s3_bucket_detail

S3BucketDetails: TypeAlias = list[
    "capo_guardduty.types.s3_bucket_detail.S3BucketDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> S3BucketDetails:
    import capo_guardduty.types.s3_bucket_detail

    out: S3BucketDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.s3_bucket_detail._deserialize_json(item))
    return out

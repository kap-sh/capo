"""Generated from Smithy shape ``com.amazonaws.guardduty#S3ObjectDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.s3_object_detail

S3ObjectDetails: TypeAlias = list[
    "capo_guardduty.types.s3_object_detail.S3ObjectDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> S3ObjectDetails:
    import capo_guardduty.types.s3_object_detail

    out: S3ObjectDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.s3_object_detail._deserialize_json(item))
    return out

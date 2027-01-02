"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfBucketMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.bucket_metadata

__listOfBucketMetadata: TypeAlias = list[
    "capo_macie2.types.bucket_metadata.BucketMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfBucketMetadata:
    import capo_macie2.types.bucket_metadata

    out: __listOfBucketMetadata = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.bucket_metadata._deserialize_json(item))
    return out

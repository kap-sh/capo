"""Generated from Smithy shape ``com.amazonaws.amplifybackend#ListOfS3BucketInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifybackend.types.s3_bucket_info

ListOfS3BucketInfo: TypeAlias = list[
    "capo_amplifybackend.types.s3_bucket_info.S3BucketInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfS3BucketInfo:
    import capo_amplifybackend.types.s3_bucket_info

    out: ListOfS3BucketInfo = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifybackend.types.s3_bucket_info._deserialize_json(item))
    return out

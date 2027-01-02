"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#BucketList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.bucket

BucketList: TypeAlias = list["capo_cloudsearch_domain.types.bucket.Bucket"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BucketList:
    import capo_cloudsearch_domain.types.bucket

    out: BucketList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudsearch_domain.types.bucket._deserialize_json(item))
    return out

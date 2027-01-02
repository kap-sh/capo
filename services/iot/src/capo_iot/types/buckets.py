"""Generated from Smithy shape ``com.amazonaws.iot#Buckets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.bucket

Buckets: TypeAlias = list["capo_iot.types.bucket.Bucket"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Buckets:
    import capo_iot.types.bucket

    out: Buckets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.bucket._deserialize_json(item))
    return out

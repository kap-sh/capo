"""Generated from Smithy shape ``com.amazonaws.iot#Bucket``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.bucket_key_value
    import capo_iot.types.count


class Bucket(TypedDict, closed=True):
    key_value: NotRequired["capo_iot.types.bucket_key_value.BucketKeyValue"]
    """<p>The value counted for the particular bucket.</p>"""
    count: "capo_iot.types.count.Count"
    """<p>The number of documents that have the value counted for the particular bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Bucket:
    out: Bucket = {}  # type: ignore[typeddict-item]
    if data.get("keyValue") is not None:
        out["key_value"] = data["keyValue"]
    if data.get("count") is not None:
        out["count"] = data["count"]
    else:
        out["count"] = 0
    return out

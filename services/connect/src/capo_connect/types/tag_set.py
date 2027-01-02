"""Generated from Smithy shape ``com.amazonaws.connect#TagSet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.tag_key
    import capo_connect.types.tag_value


class TagSet(TypedDict, closed=True):
    key: NotRequired["capo_connect.types.tag_key.TagKey"]
    """<p>The tag key in the TagSet.</p>"""
    value: NotRequired["capo_connect.types.tag_value.TagValue"]
    """<p>The tag value in the tagSet.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TagSet:
    out: TagSet = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out

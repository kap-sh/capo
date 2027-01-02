"""Generated from Smithy shape ``com.amazonaws.macie2#KeyValuePair``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class KeyValuePair(TypedDict, closed=True):
    key: NotRequired["capo_macie2.types.__string.__string"]
    """<p>One part of a key-value pair that comprises a tag. A tag key is a general label that acts as a category for more specific tag values.</p>"""
    value: NotRequired["capo_macie2.types.__string.__string"]
    """<p>One part of a key-value pair that comprises a tag. A tag value acts as a descriptor for a tag key. A tag value can be an empty string.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KeyValuePair:
    out: KeyValuePair = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out

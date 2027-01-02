"""Generated from Smithy shape ``com.amazonaws.billingconductor#Attribute``."""

from typing_extensions import NotRequired, TypedDict


class Attribute(TypedDict, closed=True):
    key: NotRequired["str"]
    """<p>The key in a key-value pair that describes the margin summary.</p>"""
    value: NotRequired["str"]
    """<p>The value in a key-value pair that describes the margin summary.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Attribute:
    out: Attribute = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out

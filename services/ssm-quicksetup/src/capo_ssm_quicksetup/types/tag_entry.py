"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#TagEntry``."""

from typing_extensions import NotRequired, TypedDict


class TagEntry(TypedDict, closed=True):
    key: NotRequired["str"]
    """<p>The key for the tag.</p>"""
    value: NotRequired["str"]
    """<p>The value for the tag.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TagEntry:
    out: TagEntry = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out

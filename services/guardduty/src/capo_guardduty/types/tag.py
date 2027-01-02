"""Generated from Smithy shape ``com.amazonaws.guardduty#Tag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class Tag(TypedDict, closed=True):
    key: NotRequired["capo_guardduty.types.string.String"]
    """<p>Describes the key associated with the tag.</p>"""
    value: NotRequired["capo_guardduty.types.string.String"]
    """<p>Describes the value associated with the tag key.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Tag:
    out: Tag = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out

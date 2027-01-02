"""Generated from Smithy shape ``com.amazonaws.networkmanager#Tag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.tag_key
    import capo_networkmanager.types.tag_value


class Tag(TypedDict, closed=True):
    key: NotRequired["capo_networkmanager.types.tag_key.TagKey"]
    """<p>The tag key.</p> <p>Constraints: Maximum length of 128 characters.</p>"""
    value: NotRequired["capo_networkmanager.types.tag_value.TagValue"]
    """<p>The tag value.</p> <p>Constraints: Maximum length of 256 characters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Tag) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> Tag:
    out: Tag = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out

"""Generated from Smithy shape ``com.amazonaws.guardduty#ItemPath``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class ItemPath(TypedDict, closed=True):
    nested_item_path: NotRequired["capo_guardduty.types.string.String"]
    """<p>The nested item path where the infected file was found.</p>"""
    hash: NotRequired["capo_guardduty.types.string.String"]
    """<p>The hash value of the infected resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ItemPath:
    out: ItemPath = {}  # type: ignore[typeddict-item]
    if data.get("nestedItemPath") is not None:
        out["nested_item_path"] = data["nestedItemPath"]
    if data.get("hash") is not None:
        out["hash"] = data["hash"]
    return out

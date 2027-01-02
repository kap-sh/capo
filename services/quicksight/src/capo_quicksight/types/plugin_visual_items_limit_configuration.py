"""Generated from Smithy shape ``com.amazonaws.quicksight#PluginVisualItemsLimitConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.long


class PluginVisualItemsLimitConfiguration(TypedDict, closed=True):
    items_limit: NotRequired["capo_quicksight.types.long.Long"]
    """<p>Determines how many values are be fetched at once.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PluginVisualItemsLimitConfiguration) -> dict:
    out: dict = {}
    if "items_limit" in value:
        out["ItemsLimit"] = value["items_limit"]
    return out


def _deserialize_json(data: dict) -> PluginVisualItemsLimitConfiguration:
    out: PluginVisualItemsLimitConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ItemsLimit") is not None:
        out["items_limit"] = data["ItemsLimit"]
    return out

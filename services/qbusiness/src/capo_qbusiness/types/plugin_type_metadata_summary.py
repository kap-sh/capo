"""Generated from Smithy shape ``com.amazonaws.qbusiness#PluginTypeMetadataSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.plugin_type
    import capo_qbusiness.types.plugin_type_category
    import capo_qbusiness.types.string


class PluginTypeMetadataSummary(TypedDict, closed=True):
    type: NotRequired["capo_qbusiness.types.plugin_type.PluginType"]
    """<p>The type of the plugin.</p>"""
    category: NotRequired[
        "capo_qbusiness.types.plugin_type_category.PluginTypeCategory"
    ]
    """<p>The category of the plugin type.</p>"""
    description: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The description assigned by Amazon Q Business to a plugin. You can't modify this value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PluginTypeMetadataSummary:
    out: PluginTypeMetadataSummary = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_qbusiness.types.plugin_type

        out["type"] = capo_qbusiness.types.plugin_type._deserialize_json(data["type"])
    if data.get("category") is not None:
        import capo_qbusiness.types.plugin_type_category

        out["category"] = capo_qbusiness.types.plugin_type_category._deserialize_json(
            data["category"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out

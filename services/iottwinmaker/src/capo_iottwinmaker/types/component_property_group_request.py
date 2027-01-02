"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ComponentPropertyGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.group_type
    import capo_iottwinmaker.types.property_group_update_type
    import capo_iottwinmaker.types.property_names


class ComponentPropertyGroupRequest(TypedDict, closed=True):
    group_type: NotRequired["capo_iottwinmaker.types.group_type.GroupType"]
    """<p>The group type.</p>"""
    property_names: NotRequired["capo_iottwinmaker.types.property_names.PropertyNames"]
    """<p>The property names.</p>"""
    update_type: NotRequired[
        "capo_iottwinmaker.types.property_group_update_type.PropertyGroupUpdateType"
    ]
    """<p>The update type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentPropertyGroupRequest) -> dict:
    out: dict = {}
    if "group_type" in value:
        out["groupType"] = value["group_type"]
    if "property_names" in value:
        import capo_iottwinmaker.types.property_names

        out["propertyNames"] = capo_iottwinmaker.types.property_names._serialize_json(
            value["property_names"]
        )
    if "update_type" in value:
        out["updateType"] = value["update_type"]
    return out

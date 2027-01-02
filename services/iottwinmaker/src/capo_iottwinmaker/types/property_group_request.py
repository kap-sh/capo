"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#PropertyGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.group_type
    import capo_iottwinmaker.types.property_names


class PropertyGroupRequest(TypedDict, closed=True):
    group_type: NotRequired["capo_iottwinmaker.types.group_type.GroupType"]
    """<p>The group type.</p>"""
    property_names: NotRequired["capo_iottwinmaker.types.property_names.PropertyNames"]
    """<p>The names of properties.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PropertyGroupRequest) -> dict:
    out: dict = {}
    if "group_type" in value:
        out["groupType"] = value["group_type"]
    if "property_names" in value:
        import capo_iottwinmaker.types.property_names

        out["propertyNames"] = capo_iottwinmaker.types.property_names._serialize_json(
            value["property_names"]
        )
    return out

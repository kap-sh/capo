"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ComponentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.component_property_group_requests
    import capo_iottwinmaker.types.component_type_id
    import capo_iottwinmaker.types.description
    import capo_iottwinmaker.types.property_requests


class ComponentRequest(TypedDict, closed=True):
    description: NotRequired["capo_iottwinmaker.types.description.Description"]
    """<p>The description of the component request.</p>"""
    component_type_id: NotRequired[
        "capo_iottwinmaker.types.component_type_id.ComponentTypeId"
    ]
    """<p>The ID of the component type.</p>"""
    properties: NotRequired[
        "capo_iottwinmaker.types.property_requests.PropertyRequests"
    ]
    """<p>An object that maps strings to the properties to set in the component type. Each string in the mapping must be unique to this object.</p>"""
    property_groups: NotRequired[
        "capo_iottwinmaker.types.component_property_group_requests.ComponentPropertyGroupRequests"
    ]
    """<p>The property groups.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "component_type_id" in value:
        out["componentTypeId"] = value["component_type_id"]
    if "properties" in value:
        import capo_iottwinmaker.types.property_requests

        out["properties"] = capo_iottwinmaker.types.property_requests._serialize_json(
            value["properties"]
        )
    if "property_groups" in value:
        import capo_iottwinmaker.types.component_property_group_requests

        out["propertyGroups"] = (
            capo_iottwinmaker.types.component_property_group_requests._serialize_json(
                value["property_groups"]
            )
        )
    return out

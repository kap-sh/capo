"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ComponentUpdateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.component_property_group_requests
    import capo_iottwinmaker.types.component_type_id
    import capo_iottwinmaker.types.component_update_type
    import capo_iottwinmaker.types.description
    import capo_iottwinmaker.types.property_requests


class ComponentUpdateRequest(TypedDict, closed=True):
    update_type: NotRequired[
        "capo_iottwinmaker.types.component_update_type.ComponentUpdateType"
    ]
    """<p>The update type of the component update request.</p>"""
    description: NotRequired["capo_iottwinmaker.types.description.Description"]
    """<p>The description of the component type.</p>"""
    component_type_id: NotRequired[
        "capo_iottwinmaker.types.component_type_id.ComponentTypeId"
    ]
    """<p>The ID of the component type.</p>"""
    property_updates: NotRequired[
        "capo_iottwinmaker.types.property_requests.PropertyRequests"
    ]
    """<p>An object that maps strings to the properties to set in the component type update. Each string in the mapping must be unique to this object.</p>"""
    property_group_updates: NotRequired[
        "capo_iottwinmaker.types.component_property_group_requests.ComponentPropertyGroupRequests"
    ]
    """<p>The property group updates.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComponentUpdateRequest) -> dict:
    out: dict = {}
    if "update_type" in value:
        out["updateType"] = value["update_type"]
    if "description" in value:
        out["description"] = value["description"]
    if "component_type_id" in value:
        out["componentTypeId"] = value["component_type_id"]
    if "property_updates" in value:
        import capo_iottwinmaker.types.property_requests

        out["propertyUpdates"] = (
            capo_iottwinmaker.types.property_requests._serialize_json(
                value["property_updates"]
            )
        )
    if "property_group_updates" in value:
        import capo_iottwinmaker.types.component_property_group_requests

        out["propertyGroupUpdates"] = (
            capo_iottwinmaker.types.component_property_group_requests._serialize_json(
                value["property_group_updates"]
            )
        )
    return out

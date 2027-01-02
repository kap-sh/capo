"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ComponentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.boolean
    import capo_iottwinmaker.types.component_property_group_responses
    import capo_iottwinmaker.types.component_type_id
    import capo_iottwinmaker.types.composite_component_response
    import capo_iottwinmaker.types.description
    import capo_iottwinmaker.types.name
    import capo_iottwinmaker.types.property_responses
    import capo_iottwinmaker.types.status
    import capo_iottwinmaker.types.string
    import capo_iottwinmaker.types.sync_source


class ComponentResponse(TypedDict, closed=True):
    component_name: NotRequired["capo_iottwinmaker.types.name.Name"]
    """<p>The name of the component.</p>"""
    description: NotRequired["capo_iottwinmaker.types.description.Description"]
    """<p>The description of the component type.</p>"""
    component_type_id: NotRequired[
        "capo_iottwinmaker.types.component_type_id.ComponentTypeId"
    ]
    """<p>The ID of the component type.</p>"""
    status: NotRequired["capo_iottwinmaker.types.status.Status"]
    """<p>The status of the component type.</p>"""
    defined_in: NotRequired["capo_iottwinmaker.types.string.String"]
    """<p>The name of the property definition set in the request.</p>"""
    properties: NotRequired[
        "capo_iottwinmaker.types.property_responses.PropertyResponses"
    ]
    """<p>An object that maps strings to the properties to set in the component type. Each string in the mapping must be unique to this object.</p>"""
    property_groups: NotRequired[
        "capo_iottwinmaker.types.component_property_group_responses.ComponentPropertyGroupResponses"
    ]
    """<p>The property groups.</p>"""
    sync_source: NotRequired["capo_iottwinmaker.types.sync_source.SyncSource"]
    """<p>The syncSource of the sync job, if this entity was created by a sync job.</p>"""
    are_all_properties_returned: NotRequired["capo_iottwinmaker.types.boolean.Boolean"]
    """<p>This flag notes whether all properties of the component are returned in the API response. The maximum number of properties returned is 800.</p>"""
    composite_components: NotRequired[
        "capo_iottwinmaker.types.composite_component_response.CompositeComponentResponse"
    ]
    """<p>This lists objects that contain information about the <code>compositeComponents</code>.</p>"""
    are_all_composite_components_returned: NotRequired[
        "capo_iottwinmaker.types.boolean.Boolean"
    ]
    """<p>This flag notes whether all <code>compositeComponents</code> are returned in the API response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ComponentResponse:
    out: ComponentResponse = {}  # type: ignore[typeddict-item]
    if data.get("componentName") is not None:
        out["component_name"] = data["componentName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("componentTypeId") is not None:
        out["component_type_id"] = data["componentTypeId"]
    if data.get("status") is not None:
        import capo_iottwinmaker.types.status

        out["status"] = capo_iottwinmaker.types.status._deserialize_json(data["status"])
    if data.get("definedIn") is not None:
        out["defined_in"] = data["definedIn"]
    if data.get("properties") is not None:
        import capo_iottwinmaker.types.property_responses

        out["properties"] = (
            capo_iottwinmaker.types.property_responses._deserialize_json(
                data["properties"]
            )
        )
    if data.get("propertyGroups") is not None:
        import capo_iottwinmaker.types.component_property_group_responses

        out["property_groups"] = (
            capo_iottwinmaker.types.component_property_group_responses._deserialize_json(
                data["propertyGroups"]
            )
        )
    if data.get("syncSource") is not None:
        out["sync_source"] = data["syncSource"]
    if data.get("areAllPropertiesReturned") is not None:
        out["are_all_properties_returned"] = data["areAllPropertiesReturned"]
    if data.get("compositeComponents") is not None:
        import capo_iottwinmaker.types.composite_component_response

        out["composite_components"] = (
            capo_iottwinmaker.types.composite_component_response._deserialize_json(
                data["compositeComponents"]
            )
        )
    if data.get("areAllCompositeComponentsReturned") is not None:
        out["are_all_composite_components_returned"] = data[
            "areAllCompositeComponentsReturned"
        ]
    return out

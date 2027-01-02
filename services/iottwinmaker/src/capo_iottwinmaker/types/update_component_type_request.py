"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#UpdateComponentTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.boolean
    import capo_iottwinmaker.types.component_type_id
    import capo_iottwinmaker.types.component_type_name
    import capo_iottwinmaker.types.composite_component_types_request
    import capo_iottwinmaker.types.description
    import capo_iottwinmaker.types.extends_from
    import capo_iottwinmaker.types.functions_request
    import capo_iottwinmaker.types.id
    import capo_iottwinmaker.types.property_definitions_request
    import capo_iottwinmaker.types.property_groups_request


class UpdateComponentTypeRequest(TypedDict, closed=True):
    workspace_id: "capo_iottwinmaker.types.id.Id"
    """<p>The ID of the workspace.</p>"""
    is_singleton: NotRequired["capo_iottwinmaker.types.boolean.Boolean"]
    """<p>A Boolean value that specifies whether an entity can have more than one component of this type.</p>"""
    component_type_id: "capo_iottwinmaker.types.component_type_id.ComponentTypeId"
    """<p>The ID of the component type.</p>"""
    description: NotRequired["capo_iottwinmaker.types.description.Description"]
    """<p>The description of the component type.</p>"""
    property_definitions: NotRequired[
        "capo_iottwinmaker.types.property_definitions_request.PropertyDefinitionsRequest"
    ]
    """<p>An object that maps strings to the property definitions in the component type. Each string in the mapping must be unique to this object.</p>"""
    extends_from: NotRequired["capo_iottwinmaker.types.extends_from.ExtendsFrom"]
    """<p>Specifies the component type that this component type extends.</p>"""
    functions: NotRequired["capo_iottwinmaker.types.functions_request.FunctionsRequest"]
    """<p>An object that maps strings to the functions in the component type. Each string in the mapping must be unique to this object.</p>"""
    property_groups: NotRequired[
        "capo_iottwinmaker.types.property_groups_request.PropertyGroupsRequest"
    ]
    """<p>The property groups.</p>"""
    component_type_name: NotRequired[
        "capo_iottwinmaker.types.component_type_name.ComponentTypeName"
    ]
    """<p>The component type name.</p>"""
    composite_component_types: NotRequired[
        "capo_iottwinmaker.types.composite_component_types_request.CompositeComponentTypesRequest"
    ]
    """<p>This is an object that maps strings to <code>compositeComponentTypes</code> of the <code>componentType</code>. <code>CompositeComponentType</code> is referenced by <code>componentTypeId</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateComponentTypeRequest) -> dict:
    out: dict = {}
    if "is_singleton" in value:
        out["isSingleton"] = value["is_singleton"]
    if "description" in value:
        out["description"] = value["description"]
    if "property_definitions" in value:
        import capo_iottwinmaker.types.property_definitions_request

        out["propertyDefinitions"] = (
            capo_iottwinmaker.types.property_definitions_request._serialize_json(
                value["property_definitions"]
            )
        )
    if "extends_from" in value:
        import capo_iottwinmaker.types.extends_from

        out["extendsFrom"] = capo_iottwinmaker.types.extends_from._serialize_json(
            value["extends_from"]
        )
    if "functions" in value:
        import capo_iottwinmaker.types.functions_request

        out["functions"] = capo_iottwinmaker.types.functions_request._serialize_json(
            value["functions"]
        )
    if "property_groups" in value:
        import capo_iottwinmaker.types.property_groups_request

        out["propertyGroups"] = (
            capo_iottwinmaker.types.property_groups_request._serialize_json(
                value["property_groups"]
            )
        )
    if "component_type_name" in value:
        out["componentTypeName"] = value["component_type_name"]
    if "composite_component_types" in value:
        import capo_iottwinmaker.types.composite_component_types_request

        out["compositeComponentTypes"] = (
            capo_iottwinmaker.types.composite_component_types_request._serialize_json(
                value["composite_component_types"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.clouddirectory#TypedLinkFacetAttributeUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.typed_link_attribute_definition
    import capo_clouddirectory.types.update_action_type


class TypedLinkFacetAttributeUpdate(TypedDict, closed=True):
    attribute: "capo_clouddirectory.types.typed_link_attribute_definition.TypedLinkAttributeDefinition"
    """<p>The attribute to update.</p>"""
    action: "capo_clouddirectory.types.update_action_type.UpdateActionType"
    """<p>The action to perform when updating the attribute.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TypedLinkFacetAttributeUpdate) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.typed_link_attribute_definition

    out["Attribute"] = (
        capo_clouddirectory.types.typed_link_attribute_definition._serialize_json(
            value["attribute"]
        )
    )
    import capo_clouddirectory.types.update_action_type

    out["Action"] = capo_clouddirectory.types.update_action_type._serialize_json(
        value["action"]
    )
    return out

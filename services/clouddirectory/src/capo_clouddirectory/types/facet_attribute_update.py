"""Generated from Smithy shape ``com.amazonaws.clouddirectory#FacetAttributeUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.facet_attribute
    import capo_clouddirectory.types.update_action_type


class FacetAttributeUpdate(TypedDict, closed=True):
    attribute: NotRequired["capo_clouddirectory.types.facet_attribute.FacetAttribute"]
    """<p>The attribute to update.</p>"""
    action: NotRequired["capo_clouddirectory.types.update_action_type.UpdateActionType"]
    """<p>The action to perform when updating the attribute.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FacetAttributeUpdate) -> dict:
    out: dict = {}
    if "attribute" in value:
        import capo_clouddirectory.types.facet_attribute

        out["Attribute"] = capo_clouddirectory.types.facet_attribute._serialize_json(
            value["attribute"]
        )
    if "action" in value:
        import capo_clouddirectory.types.update_action_type

        out["Action"] = capo_clouddirectory.types.update_action_type._serialize_json(
            value["action"]
        )
    return out

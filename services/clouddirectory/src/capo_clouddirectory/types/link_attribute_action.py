"""Generated from Smithy shape ``com.amazonaws.clouddirectory#LinkAttributeAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.typed_attribute_value
    import capo_clouddirectory.types.update_action_type


class LinkAttributeAction(TypedDict, closed=True):
    attribute_action_type: NotRequired[
        "capo_clouddirectory.types.update_action_type.UpdateActionType"
    ]
    """<p>A type that can be either <code>UPDATE_OR_CREATE</code> or <code>DELETE</code>.</p>"""
    attribute_update_value: NotRequired[
        "capo_clouddirectory.types.typed_attribute_value.TypedAttributeValue"
    ]
    """<p>The value that you want to update to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LinkAttributeAction) -> dict:
    out: dict = {}
    if "attribute_action_type" in value:
        import capo_clouddirectory.types.update_action_type

        out["AttributeActionType"] = (
            capo_clouddirectory.types.update_action_type._serialize_json(
                value["attribute_action_type"]
            )
        )
    if "attribute_update_value" in value:
        import capo_clouddirectory.types.typed_attribute_value

        out["AttributeUpdateValue"] = (
            capo_clouddirectory.types.typed_attribute_value._serialize_json(
                value["attribute_update_value"]
            )
        )
    return out

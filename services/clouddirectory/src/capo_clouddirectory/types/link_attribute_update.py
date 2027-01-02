"""Generated from Smithy shape ``com.amazonaws.clouddirectory#LinkAttributeUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.attribute_key
    import capo_clouddirectory.types.link_attribute_action


class LinkAttributeUpdate(TypedDict, closed=True):
    attribute_key: NotRequired["capo_clouddirectory.types.attribute_key.AttributeKey"]
    """<p>The key of the attribute being updated.</p>"""
    attribute_action: NotRequired[
        "capo_clouddirectory.types.link_attribute_action.LinkAttributeAction"
    ]
    """<p>The action to perform as part of the attribute update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LinkAttributeUpdate) -> dict:
    out: dict = {}
    if "attribute_key" in value:
        import capo_clouddirectory.types.attribute_key

        out["AttributeKey"] = capo_clouddirectory.types.attribute_key._serialize_json(
            value["attribute_key"]
        )
    if "attribute_action" in value:
        import capo_clouddirectory.types.link_attribute_action

        out["AttributeAction"] = (
            capo_clouddirectory.types.link_attribute_action._serialize_json(
                value["attribute_action"]
            )
        )
    return out

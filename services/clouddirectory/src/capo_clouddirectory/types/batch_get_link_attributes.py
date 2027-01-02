"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchGetLinkAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.attribute_name_list
    import capo_clouddirectory.types.typed_link_specifier


class BatchGetLinkAttributes(TypedDict, closed=True):
    typed_link_specifier: (
        "capo_clouddirectory.types.typed_link_specifier.TypedLinkSpecifier"
    )
    """<p>Allows a typed link specifier to be accepted as input.</p>"""
    attribute_names: "capo_clouddirectory.types.attribute_name_list.AttributeNameList"
    """<p>A list of attribute names whose values will be retrieved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetLinkAttributes) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.typed_link_specifier

    out["TypedLinkSpecifier"] = (
        capo_clouddirectory.types.typed_link_specifier._serialize_json(
            value["typed_link_specifier"]
        )
    )
    import capo_clouddirectory.types.attribute_name_list

    out["AttributeNames"] = (
        capo_clouddirectory.types.attribute_name_list._serialize_json(
            value["attribute_names"]
        )
    )
    return out

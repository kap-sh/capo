"""Generated from Smithy shape ``com.amazonaws.clouddirectory#IndexAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.attribute_key_and_value_list
    import capo_clouddirectory.types.object_identifier


class IndexAttachment(TypedDict, closed=True):
    indexed_attributes: NotRequired[
        "capo_clouddirectory.types.attribute_key_and_value_list.AttributeKeyAndValueList"
    ]
    """<p>The indexed attribute values.</p>"""
    object_identifier: NotRequired[
        "capo_clouddirectory.types.object_identifier.ObjectIdentifier"
    ]
    """<p>In response to <a>ListIndex</a>, the <code>ObjectIdentifier</code> of the object attached to the index. In response to <a>ListAttachedIndices</a>, the <code>ObjectIdentifier</code> of the index attached to the object. This field will always contain the <code>ObjectIdentifier</code> of the object on the opposite side of the attachment specified in the query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IndexAttachment:
    out: IndexAttachment = {}  # type: ignore[typeddict-item]
    if data.get("IndexedAttributes") is not None:
        import capo_clouddirectory.types.attribute_key_and_value_list

        out["indexed_attributes"] = (
            capo_clouddirectory.types.attribute_key_and_value_list._deserialize_json(
                data["IndexedAttributes"]
            )
        )
    if data.get("ObjectIdentifier") is not None:
        out["object_identifier"] = data["ObjectIdentifier"]
    return out

"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchUpdateObjectAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_attribute_update_list
    import capo_clouddirectory.types.object_reference


class BatchUpdateObjectAttributes(TypedDict, closed=True):
    object_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>Reference that identifies the object.</p>"""
    attribute_updates: "capo_clouddirectory.types.object_attribute_update_list.ObjectAttributeUpdateList"
    """<p>Attributes update structure.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchUpdateObjectAttributes) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.object_reference

    out["ObjectReference"] = capo_clouddirectory.types.object_reference._serialize_json(
        value["object_reference"]
    )
    import capo_clouddirectory.types.object_attribute_update_list

    out["AttributeUpdates"] = (
        capo_clouddirectory.types.object_attribute_update_list._serialize_json(
            value["attribute_updates"]
        )
    )
    return out

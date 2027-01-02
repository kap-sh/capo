"""Generated from Smithy shape ``com.amazonaws.clouddirectory#UpdateObjectAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn
    import capo_clouddirectory.types.object_attribute_update_list
    import capo_clouddirectory.types.object_reference


class UpdateObjectAttributesRequest(TypedDict, closed=True):
    directory_arn: "capo_clouddirectory.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) that is associated with the <a>Directory</a> where the object resides. For more information, see <a>arns</a>.</p>"""
    object_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>The reference that identifies the object.</p>"""
    attribute_updates: "capo_clouddirectory.types.object_attribute_update_list.ObjectAttributeUpdateList"
    """<p>The attributes update structure.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateObjectAttributesRequest) -> dict:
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

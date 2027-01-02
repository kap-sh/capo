"""Generated from Smithy shape ``com.amazonaws.clouddirectory#AttachObjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn
    import capo_clouddirectory.types.link_name
    import capo_clouddirectory.types.object_reference


class AttachObjectRequest(TypedDict, closed=True):
    directory_arn: "capo_clouddirectory.types.arn.Arn"
    """<p>Amazon Resource Name (ARN) that is associated with the <a>Directory</a> where both objects reside. For more information, see <a>arns</a>.</p>"""
    parent_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>The parent object reference.</p>"""
    child_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>The child object reference to be attached to the object.</p>"""
    link_name: "capo_clouddirectory.types.link_name.LinkName"
    """<p>The link name with which the child object is attached to the parent.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AttachObjectRequest) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.object_reference

    out["ParentReference"] = capo_clouddirectory.types.object_reference._serialize_json(
        value["parent_reference"]
    )
    import capo_clouddirectory.types.object_reference

    out["ChildReference"] = capo_clouddirectory.types.object_reference._serialize_json(
        value["child_reference"]
    )
    out["LinkName"] = value["link_name"]
    return out

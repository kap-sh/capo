"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchDetachObject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.batch_reference_name
    import capo_clouddirectory.types.link_name
    import capo_clouddirectory.types.object_reference


class BatchDetachObject(TypedDict, closed=True):
    parent_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>Parent reference from which the object with the specified link name is detached.</p>"""
    link_name: "capo_clouddirectory.types.link_name.LinkName"
    """<p>The name of the link.</p>"""
    batch_reference_name: NotRequired[
        "capo_clouddirectory.types.batch_reference_name.BatchReferenceName"
    ]
    """<p>The batch reference name. See <a href="https://docs.aws.amazon.com/clouddirectory/latest/developerguide/transaction_support.html">Transaction Support</a> for more information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDetachObject) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.object_reference

    out["ParentReference"] = capo_clouddirectory.types.object_reference._serialize_json(
        value["parent_reference"]
    )
    out["LinkName"] = value["link_name"]
    if "batch_reference_name" in value:
        out["BatchReferenceName"] = value["batch_reference_name"]
    return out

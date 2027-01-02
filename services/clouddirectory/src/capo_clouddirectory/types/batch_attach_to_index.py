"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchAttachToIndex``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_reference


class BatchAttachToIndex(TypedDict, closed=True):
    index_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>A reference to the index that you are attaching the object to.</p>"""
    target_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>A reference to the object that you are attaching to the index.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchAttachToIndex) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.object_reference

    out["IndexReference"] = capo_clouddirectory.types.object_reference._serialize_json(
        value["index_reference"]
    )
    import capo_clouddirectory.types.object_reference

    out["TargetReference"] = capo_clouddirectory.types.object_reference._serialize_json(
        value["target_reference"]
    )
    return out

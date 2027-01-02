"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchDetachFromIndex``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_reference


class BatchDetachFromIndex(TypedDict, closed=True):
    index_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>A reference to the index object.</p>"""
    target_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>A reference to the object being detached from the index.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDetachFromIndex) -> dict:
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

"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchGetObjectInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_reference


class BatchGetObjectInformation(TypedDict, closed=True):
    object_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>A reference to the object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetObjectInformation) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.object_reference

    out["ObjectReference"] = capo_clouddirectory.types.object_reference._serialize_json(
        value["object_reference"]
    )
    return out

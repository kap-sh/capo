"""Generated from Smithy shape ``com.amazonaws.clouddirectory#DetachObjectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_identifier


class DetachObjectResponse(TypedDict, closed=True):
    detached_object_identifier: NotRequired[
        "capo_clouddirectory.types.object_identifier.ObjectIdentifier"
    ]
    """<p>The <code>ObjectIdentifier</code> that was detached from the object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetachObjectResponse:
    out: DetachObjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("DetachedObjectIdentifier") is not None:
        out["detached_object_identifier"] = data["DetachedObjectIdentifier"]
    return out

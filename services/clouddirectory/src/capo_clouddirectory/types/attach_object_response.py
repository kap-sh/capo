"""Generated from Smithy shape ``com.amazonaws.clouddirectory#AttachObjectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_identifier


class AttachObjectResponse(TypedDict, closed=True):
    attached_object_identifier: NotRequired[
        "capo_clouddirectory.types.object_identifier.ObjectIdentifier"
    ]
    """<p>The attached <code>ObjectIdentifier</code>, which is the child <code>ObjectIdentifier</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AttachObjectResponse:
    out: AttachObjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("AttachedObjectIdentifier") is not None:
        out["attached_object_identifier"] = data["AttachedObjectIdentifier"]
    return out

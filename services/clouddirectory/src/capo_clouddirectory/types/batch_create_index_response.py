"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchCreateIndexResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_identifier


class BatchCreateIndexResponse(TypedDict, closed=True):
    object_identifier: NotRequired[
        "capo_clouddirectory.types.object_identifier.ObjectIdentifier"
    ]
    """<p>The <code>ObjectIdentifier</code> of the index created by this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchCreateIndexResponse:
    out: BatchCreateIndexResponse = {}  # type: ignore[typeddict-item]
    if data.get("ObjectIdentifier") is not None:
        out["object_identifier"] = data["ObjectIdentifier"]
    return out

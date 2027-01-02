"""Generated from Smithy shape ``com.amazonaws.clouddirectory#CreateObjectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.object_identifier


class CreateObjectResponse(TypedDict, closed=True):
    object_identifier: NotRequired[
        "capo_clouddirectory.types.object_identifier.ObjectIdentifier"
    ]
    """<p>The identifier that is associated with the object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateObjectResponse:
    out: CreateObjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("ObjectIdentifier") is not None:
        out["object_identifier"] = data["ObjectIdentifier"]
    return out

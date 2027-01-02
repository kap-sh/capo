"""Generated from Smithy shape ``com.amazonaws.signer#AddProfilePermissionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.string


class AddProfilePermissionResponse(TypedDict, closed=True):
    revision_id: NotRequired["capo_signer.types.string.String"]
    """<p>A unique identifier for the current profile revision.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddProfilePermissionResponse:
    out: AddProfilePermissionResponse = {}  # type: ignore[typeddict-item]
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    return out

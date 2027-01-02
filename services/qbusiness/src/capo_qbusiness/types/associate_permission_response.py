"""Generated from Smithy shape ``com.amazonaws.qbusiness#AssociatePermissionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.string


class AssociatePermissionResponse(TypedDict, closed=True):
    statement: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The JSON representation of the added permission statement.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociatePermissionResponse:
    out: AssociatePermissionResponse = {}  # type: ignore[typeddict-item]
    if data.get("statement") is not None:
        out["statement"] = data["statement"]
    return out

"""Generated from Smithy shape ``com.amazonaws.guardduty#CreateIPSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class CreateIPSetResponse(TypedDict, closed=True):
    ip_set_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ID of the IPSet resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateIPSetResponse:
    out: CreateIPSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("ipSetId") is not None:
        out["ip_set_id"] = data["ipSetId"]
    return out

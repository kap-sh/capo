"""Generated from Smithy shape ``com.amazonaws.guardduty#CreateThreatEntitySetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class CreateThreatEntitySetResponse(TypedDict, closed=True):
    threat_entity_set_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ID returned by GuardDuty after creation of the threat entity set resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateThreatEntitySetResponse:
    out: CreateThreatEntitySetResponse = {}  # type: ignore[typeddict-item]
    if data.get("threatEntitySetId") is not None:
        out["threat_entity_set_id"] = data["threatEntitySetId"]
    return out

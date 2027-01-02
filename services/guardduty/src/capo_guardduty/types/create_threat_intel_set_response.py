"""Generated from Smithy shape ``com.amazonaws.guardduty#CreateThreatIntelSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class CreateThreatIntelSetResponse(TypedDict, closed=True):
    threat_intel_set_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ID of the ThreatIntelSet resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateThreatIntelSetResponse:
    out: CreateThreatIntelSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("threatIntelSetId") is not None:
        out["threat_intel_set_id"] = data["threatIntelSetId"]
    return out

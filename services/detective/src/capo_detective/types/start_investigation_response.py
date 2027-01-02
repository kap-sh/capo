"""Generated from Smithy shape ``com.amazonaws.detective#StartInvestigationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.investigation_id


class StartInvestigationResponse(TypedDict, closed=True):
    investigation_id: NotRequired[
        "capo_detective.types.investigation_id.InvestigationId"
    ]
    """<p>The investigation ID of the investigation report.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartInvestigationResponse:
    out: StartInvestigationResponse = {}  # type: ignore[typeddict-item]
    if data.get("InvestigationId") is not None:
        out["investigation_id"] = data["InvestigationId"]
    return out

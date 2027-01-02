"""Generated from Smithy shape ``com.amazonaws.aiops#GetInvestigationGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_aiops.types.investigation_group_identifier


class GetInvestigationGroupRequest(TypedDict, closed=True):
    identifier: (
        "capo_aiops.types.investigation_group_identifier.InvestigationGroupIdentifier"
    )
    """<p>Specify either the name or the ARN of the investigation group that you want to view. This is used to set the name of the investigation group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetInvestigationGroupRequest) -> dict:
    out: dict = {}
    return out

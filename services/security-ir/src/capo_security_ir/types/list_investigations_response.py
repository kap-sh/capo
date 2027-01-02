"""Generated from Smithy shape ``com.amazonaws.securityir#ListInvestigationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.investigation_action_list


class ListInvestigationsResponse(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>An optional string that, if supplied on subsequent calls to ListInvestigations, allows the API to fetch the next page of results.</p>"""
    investigation_actions: (
        "capo_security_ir.types.investigation_action_list.InvestigationActionList"
    )
    """<p>A list of investigation actions associated with the returned investigations. Each action represents a specific step or activity performed during the investigation process.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInvestigationsResponse:
    out: ListInvestigationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("investigationActions") is not None:
        import capo_security_ir.types.investigation_action_list

        out["investigation_actions"] = (
            capo_security_ir.types.investigation_action_list._deserialize_json(
                data["investigationActions"]
            )
        )
    else:
        out["investigation_actions"] = []
    return out

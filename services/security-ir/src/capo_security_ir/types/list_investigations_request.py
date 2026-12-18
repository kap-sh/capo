"""Generated from Smithy shape ``com.amazonaws.securityir#ListInvestigationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.case_id


class ListInvestigationsRequest(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>An optional string that, if supplied, must be copied from the output of a previous call to ListInvestigations. When provided in this manner, the API fetches the next page of results.</p>"""
    max_results: NotRequired["int"]
    """<p>Optional element for ListInvestigations to limit the number of responses.</p>"""
    case_id: "capo_security_ir.types.case_id.CaseId"
    """<p>Required element that specifies the unique identifier of the case for which to list investigations.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListInvestigationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListInvestigationsRequest:
    out: ListInvestigationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("caseId") is not None:
        out["case_id"] = data["caseId"]
    else:
        out["case_id"] = ""
    return out

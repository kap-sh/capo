"""Generated from Smithy shape ``com.amazonaws.connectcases#ConnectCaseFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.case_id


class ConnectCaseFilter(TypedDict, closed=True):
    case_id: NotRequired["capo_connectcases.types.case_id.CaseId"]
    """<p>A unique identifier of the case.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectCaseFilter) -> dict:
    out: dict = {}
    if "case_id" in value:
        out["caseId"] = value["case_id"]
    return out

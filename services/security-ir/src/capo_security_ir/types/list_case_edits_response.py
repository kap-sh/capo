"""Generated from Smithy shape ``com.amazonaws.securityir#ListCaseEditsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.case_edit_items


class ListCaseEditsResponse(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>An optional string that, if supplied on subsequent calls to ListCaseEdits, allows the API to fetch the next page of results. </p>"""
    items: NotRequired["capo_security_ir.types.case_edit_items.CaseEditItems"]
    """<p>Response element for ListCaseEdits that includes the action, event timestamp, message, and principal for the response. </p>"""
    total: NotRequired["int"]
    """<p>Response element for ListCaseEdits that identifies the total number of edits.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCaseEditsResponse:
    out: ListCaseEditsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_security_ir.types.case_edit_items

        out["items"] = capo_security_ir.types.case_edit_items._deserialize_json(
            data["items"]
        )
    if data.get("total") is not None:
        out["total"] = data["total"]
    return out

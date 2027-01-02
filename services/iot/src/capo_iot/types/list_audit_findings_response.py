"""Generated from Smithy shape ``com.amazonaws.iot#ListAuditFindingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_findings
    import capo_iot.types.next_token


class ListAuditFindingsResponse(TypedDict, closed=True):
    findings: NotRequired["capo_iot.types.audit_findings.AuditFindings"]
    """<p>The findings (results) of the audit.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAuditFindingsResponse:
    out: ListAuditFindingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("findings") is not None:
        import capo_iot.types.audit_findings

        out["findings"] = capo_iot.types.audit_findings._deserialize_json(
            data["findings"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

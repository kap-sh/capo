"""Generated from Smithy shape ``com.amazonaws.iot#DescribeAuditFindingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_finding


class DescribeAuditFindingResponse(TypedDict, closed=True):
    finding: NotRequired["capo_iot.types.audit_finding.AuditFinding"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAuditFindingResponse:
    out: DescribeAuditFindingResponse = {}  # type: ignore[typeddict-item]
    if data.get("finding") is not None:
        import capo_iot.types.audit_finding

        out["finding"] = capo_iot.types.audit_finding._deserialize_json(data["finding"])
    return out

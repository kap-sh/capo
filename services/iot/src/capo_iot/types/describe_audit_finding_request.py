"""Generated from Smithy shape ``com.amazonaws.iot#DescribeAuditFindingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.finding_id


class DescribeAuditFindingRequest(TypedDict, closed=True):
    finding_id: "capo_iot.types.finding_id.FindingId"
    """<p>A unique identifier for a single audit finding. You can use this identifier to apply mitigation actions to the finding.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAuditFindingRequest) -> dict:
    out: dict = {}
    return out

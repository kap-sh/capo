"""Generated from Smithy shape ``com.amazonaws.iot#CreateScheduledAuditResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.scheduled_audit_arn


class CreateScheduledAuditResponse(TypedDict, closed=True):
    scheduled_audit_arn: NotRequired[
        "capo_iot.types.scheduled_audit_arn.ScheduledAuditArn"
    ]
    """<p>The ARN of the scheduled audit.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateScheduledAuditResponse:
    out: CreateScheduledAuditResponse = {}  # type: ignore[typeddict-item]
    if data.get("scheduledAuditArn") is not None:
        out["scheduled_audit_arn"] = data["scheduledAuditArn"]
    return out

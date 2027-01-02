"""Generated from Smithy shape ``com.amazonaws.iot#DescribeAuditSuppressionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_check_name
    import capo_iot.types.resource_identifier


class DescribeAuditSuppressionRequest(TypedDict, closed=True):
    check_name: "capo_iot.types.audit_check_name.AuditCheckName"
    resource_identifier: "capo_iot.types.resource_identifier.ResourceIdentifier"


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAuditSuppressionRequest) -> dict:
    out: dict = {}
    out["checkName"] = value["check_name"]
    import capo_iot.types.resource_identifier

    out["resourceIdentifier"] = capo_iot.types.resource_identifier._serialize_json(
        value["resource_identifier"]
    )
    return out

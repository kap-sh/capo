"""Generated from Smithy shape ``com.amazonaws.iot#AuditDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.audit_check_details
    import capo_iot.types.audit_check_name

AuditDetails: TypeAlias = dict[
    "capo_iot.types.audit_check_name.AuditCheckName",
    "capo_iot.types.audit_check_details.AuditCheckDetails",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuditDetails:
    out: AuditDetails = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_iot.types.audit_check_details

        out[key] = capo_iot.types.audit_check_details._deserialize_json(value)
    return out

"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#StatusReasonCodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.status_reason_code

StatusReasonCodes: TypeAlias = list[
    "capo_partnercentral_benefits.types.status_reason_code.StatusReasonCode"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> StatusReasonCodes:
    return [item for item in data if item is not None]

"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackComplianceResourceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.string_with_char_limit256

ConformancePackComplianceResourceIds: TypeAlias = list[
    "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConformancePackComplianceResourceIds) -> list:
    return list(value)

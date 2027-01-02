"""Generated from Smithy shape ``com.amazonaws.configservice#ComplianceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.compliance_type

ComplianceTypes: TypeAlias = list[
    "capo_config_service.types.compliance_type.ComplianceType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComplianceTypes) -> list:
    import capo_config_service.types.compliance_type

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.compliance_type._serialize_aws_json_1_1(item)
        )
    return out

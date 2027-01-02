"""Generated from Smithy shape ``com.amazonaws.ssm#ComplianceStringFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.compliance_filter_value

ComplianceStringFilterValueList: TypeAlias = list[
    "capo_ssm.types.compliance_filter_value.ComplianceFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComplianceStringFilterValueList) -> list:
    return list(value)

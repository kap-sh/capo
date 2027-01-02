"""Generated from Smithy shape ``com.amazonaws.ssm#ComplianceStringFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.compliance_string_filter

ComplianceStringFilterList: TypeAlias = list[
    "capo_ssm.types.compliance_string_filter.ComplianceStringFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComplianceStringFilterList) -> list:
    import capo_ssm.types.compliance_string_filter

    out: list = []
    for item in value:
        out.append(
            capo_ssm.types.compliance_string_filter._serialize_aws_json_1_1(item)
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.ssm#ComplianceResourceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.compliance_resource_id

ComplianceResourceIdList: TypeAlias = list[
    "capo_ssm.types.compliance_resource_id.ComplianceResourceId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComplianceResourceIdList) -> list:
    return list(value)

"""Generated from Smithy shape ``com.amazonaws.configservice#ComplianceByConfigRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.compliance_by_config_rule

ComplianceByConfigRules: TypeAlias = list[
    "capo_config_service.types.compliance_by_config_rule.ComplianceByConfigRule"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ComplianceByConfigRules:
    import capo_config_service.types.compliance_by_config_rule

    out: ComplianceByConfigRules = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.compliance_by_config_rule._deserialize_aws_json_1_1(
                item
            )
        )
    return out

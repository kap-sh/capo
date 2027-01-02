"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackRuleComplianceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_rule_compliance

ConformancePackRuleComplianceList: TypeAlias = list[
    "capo_config_service.types.conformance_pack_rule_compliance.ConformancePackRuleCompliance"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConformancePackRuleComplianceList:
    import capo_config_service.types.conformance_pack_rule_compliance

    out: ConformancePackRuleComplianceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.conformance_pack_rule_compliance._deserialize_aws_json_1_1(
                item
            )
        )
    return out

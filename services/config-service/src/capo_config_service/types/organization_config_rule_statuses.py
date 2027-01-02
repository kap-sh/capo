"""Generated from Smithy shape ``com.amazonaws.configservice#OrganizationConfigRuleStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.organization_config_rule_status

OrganizationConfigRuleStatuses: TypeAlias = list[
    "capo_config_service.types.organization_config_rule_status.OrganizationConfigRuleStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OrganizationConfigRuleStatuses:
    import capo_config_service.types.organization_config_rule_status

    out: OrganizationConfigRuleStatuses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.organization_config_rule_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.configservice#OrganizationConfigRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.organization_config_rule

OrganizationConfigRules: TypeAlias = list[
    "capo_config_service.types.organization_config_rule.OrganizationConfigRule"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OrganizationConfigRules:
    import capo_config_service.types.organization_config_rule

    out: OrganizationConfigRules = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.organization_config_rule._deserialize_aws_json_1_1(
                item
            )
        )
    return out

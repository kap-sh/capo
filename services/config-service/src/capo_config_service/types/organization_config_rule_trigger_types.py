"""Generated from Smithy shape ``com.amazonaws.configservice#OrganizationConfigRuleTriggerTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.organization_config_rule_trigger_type

OrganizationConfigRuleTriggerTypes: TypeAlias = list[
    "capo_config_service.types.organization_config_rule_trigger_type.OrganizationConfigRuleTriggerType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrganizationConfigRuleTriggerTypes) -> list:
    import capo_config_service.types.organization_config_rule_trigger_type

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.organization_config_rule_trigger_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> OrganizationConfigRuleTriggerTypes:
    import capo_config_service.types.organization_config_rule_trigger_type

    out: OrganizationConfigRuleTriggerTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.organization_config_rule_trigger_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out

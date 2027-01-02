"""Generated from Smithy shape ``com.amazonaws.configservice#OrganizationConfigRuleTriggerTypeNoSNs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.organization_config_rule_trigger_type_no_sn

OrganizationConfigRuleTriggerTypeNoSNs: TypeAlias = list[
    "capo_config_service.types.organization_config_rule_trigger_type_no_sn.OrganizationConfigRuleTriggerTypeNoSN"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrganizationConfigRuleTriggerTypeNoSNs) -> list:
    import capo_config_service.types.organization_config_rule_trigger_type_no_sn

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.organization_config_rule_trigger_type_no_sn._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> OrganizationConfigRuleTriggerTypeNoSNs:
    import capo_config_service.types.organization_config_rule_trigger_type_no_sn

    out: OrganizationConfigRuleTriggerTypeNoSNs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.organization_config_rule_trigger_type_no_sn._deserialize_aws_json_1_1(
                item
            )
        )
    return out

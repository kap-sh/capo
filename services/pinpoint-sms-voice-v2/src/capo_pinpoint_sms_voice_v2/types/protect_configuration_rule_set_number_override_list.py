"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#ProtectConfigurationRuleSetNumberOverrideList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.protect_configuration_rule_set_number_override

ProtectConfigurationRuleSetNumberOverrideList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.protect_configuration_rule_set_number_override.ProtectConfigurationRuleSetNumberOverride"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> ProtectConfigurationRuleSetNumberOverrideList:
    import capo_pinpoint_sms_voice_v2.types.protect_configuration_rule_set_number_override

    out: ProtectConfigurationRuleSetNumberOverrideList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.protect_configuration_rule_set_number_override._deserialize_aws_json_1_0(
                item
            )
        )
    return out

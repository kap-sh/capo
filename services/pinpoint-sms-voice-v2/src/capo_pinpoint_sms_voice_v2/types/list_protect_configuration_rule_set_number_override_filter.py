"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#ListProtectConfigurationRuleSetNumberOverrideFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.protect_configuration_rule_set_number_override_filter_item

ListProtectConfigurationRuleSetNumberOverrideFilter: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.protect_configuration_rule_set_number_override_filter_item.ProtectConfigurationRuleSetNumberOverrideFilterItem"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: ListProtectConfigurationRuleSetNumberOverrideFilter,
) -> list:
    import capo_pinpoint_sms_voice_v2.types.protect_configuration_rule_set_number_override_filter_item

    out: list = []
    for item in value:
        out.append(
            capo_pinpoint_sms_voice_v2.types.protect_configuration_rule_set_number_override_filter_item._serialize_aws_json_1_0(
                item
            )
        )
    return out

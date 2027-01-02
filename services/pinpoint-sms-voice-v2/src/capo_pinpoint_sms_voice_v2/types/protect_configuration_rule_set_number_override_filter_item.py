"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#ProtectConfigurationRuleSetNumberOverrideFilterItem``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.filter_value_list
    import capo_pinpoint_sms_voice_v2.types.protect_configuration_rule_set_number_override_filter_name


class ProtectConfigurationRuleSetNumberOverrideFilterItem(TypedDict, closed=True):
    name: "capo_pinpoint_sms_voice_v2.types.protect_configuration_rule_set_number_override_filter_name.ProtectConfigurationRuleSetNumberOverrideFilterName"
    """<p>The name of the attribute to filter on.</p>"""
    values: "capo_pinpoint_sms_voice_v2.types.filter_value_list.FilterValueList"
    """<p>An array values to filter for.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: ProtectConfigurationRuleSetNumberOverrideFilterItem,
) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_pinpoint_sms_voice_v2.types.filter_value_list

    out["Values"] = (
        capo_pinpoint_sms_voice_v2.types.filter_value_list._serialize_aws_json_1_0(
            value["values"]
        )
    )
    return out

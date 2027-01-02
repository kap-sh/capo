"""Generated from Smithy shape ``com.amazonaws.workmail#MobileDeviceAccessMatchedRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.mobile_device_access_matched_rule

MobileDeviceAccessMatchedRuleList: TypeAlias = list[
    "capo_workmail.types.mobile_device_access_matched_rule.MobileDeviceAccessMatchedRule"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MobileDeviceAccessMatchedRuleList:
    import capo_workmail.types.mobile_device_access_matched_rule

    out: MobileDeviceAccessMatchedRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.mobile_device_access_matched_rule._deserialize_aws_json_1_1(
                item
            )
        )
    return out

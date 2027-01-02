"""Generated from Smithy shape ``com.amazonaws.workmail#MobileDeviceAccessRulesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.mobile_device_access_rule

MobileDeviceAccessRulesList: TypeAlias = list[
    "capo_workmail.types.mobile_device_access_rule.MobileDeviceAccessRule"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MobileDeviceAccessRulesList:
    import capo_workmail.types.mobile_device_access_rule

    out: MobileDeviceAccessRulesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.mobile_device_access_rule._deserialize_aws_json_1_1(
                item
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.workmail#MobileDeviceAccessOverridesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.mobile_device_access_override

MobileDeviceAccessOverridesList: TypeAlias = list[
    "capo_workmail.types.mobile_device_access_override.MobileDeviceAccessOverride"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MobileDeviceAccessOverridesList:
    import capo_workmail.types.mobile_device_access_override

    out: MobileDeviceAccessOverridesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.mobile_device_access_override._deserialize_aws_json_1_1(
                item
            )
        )
    return out

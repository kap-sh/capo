"""Generated from Smithy shape ``com.amazonaws.configservice#DeliveryChannelStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.delivery_channel_status

DeliveryChannelStatusList: TypeAlias = list[
    "capo_config_service.types.delivery_channel_status.DeliveryChannelStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeliveryChannelStatusList:
    import capo_config_service.types.delivery_channel_status

    out: DeliveryChannelStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.delivery_channel_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out

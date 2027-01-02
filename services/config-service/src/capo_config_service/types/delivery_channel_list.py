"""Generated from Smithy shape ``com.amazonaws.configservice#DeliveryChannelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.delivery_channel

DeliveryChannelList: TypeAlias = list[
    "capo_config_service.types.delivery_channel.DeliveryChannel"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeliveryChannelList:
    import capo_config_service.types.delivery_channel

    out: DeliveryChannelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.delivery_channel._deserialize_aws_json_1_1(item)
        )
    return out

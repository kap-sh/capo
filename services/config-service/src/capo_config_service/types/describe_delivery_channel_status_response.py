"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeDeliveryChannelStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.delivery_channel_status_list


class DescribeDeliveryChannelStatusResponse(TypedDict, closed=True):
    delivery_channels_status: NotRequired[
        "capo_config_service.types.delivery_channel_status_list.DeliveryChannelStatusList"
    ]
    """<p>A list that contains the status of a specified delivery channel.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDeliveryChannelStatusResponse:
    out: DescribeDeliveryChannelStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeliveryChannelsStatus") is not None:
        import capo_config_service.types.delivery_channel_status_list

        out["delivery_channels_status"] = (
            capo_config_service.types.delivery_channel_status_list._deserialize_aws_json_1_1(
                data["DeliveryChannelsStatus"]
            )
        )
    return out

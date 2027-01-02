"""Generated from Smithy shape ``com.amazonaws.configservice#PutDeliveryChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.delivery_channel


class PutDeliveryChannelRequest(TypedDict, closed=True):
    delivery_channel: "capo_config_service.types.delivery_channel.DeliveryChannel"
    """<p>An object for the delivery channel. A delivery channel sends notifications and updated configuration states. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutDeliveryChannelRequest) -> dict:
    out: dict = {}
    import capo_config_service.types.delivery_channel

    out["DeliveryChannel"] = (
        capo_config_service.types.delivery_channel._serialize_aws_json_1_1(
            value["delivery_channel"]
        )
    )
    return out

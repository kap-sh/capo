"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#GetDeliveryDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.delivery_destination_name


class GetDeliveryDestinationRequest(TypedDict, closed=True):
    name: "capo_cloudwatch_logs.types.delivery_destination_name.DeliveryDestinationName"
    """<p>The name of the delivery destination that you want to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetDeliveryDestinationRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out

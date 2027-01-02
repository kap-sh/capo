"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DeleteDeliveryDestinationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.delivery_destination_name


class DeleteDeliveryDestinationPolicyRequest(TypedDict, closed=True):
    delivery_destination_name: (
        "capo_cloudwatch_logs.types.delivery_destination_name.DeliveryDestinationName"
    )
    """<p>The name of the delivery destination that you want to delete the policy for.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteDeliveryDestinationPolicyRequest) -> dict:
    out: dict = {}
    out["deliveryDestinationName"] = value["delivery_destination_name"]
    return out

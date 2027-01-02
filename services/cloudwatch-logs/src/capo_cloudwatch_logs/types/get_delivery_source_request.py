"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#GetDeliverySourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.delivery_source_name


class GetDeliverySourceRequest(TypedDict, closed=True):
    name: "capo_cloudwatch_logs.types.delivery_source_name.DeliverySourceName"
    """<p>The name of the delivery source that you want to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetDeliverySourceRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out

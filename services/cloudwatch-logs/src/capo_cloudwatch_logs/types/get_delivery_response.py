"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#GetDeliveryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.delivery


class GetDeliveryResponse(TypedDict, closed=True):
    delivery: NotRequired["capo_cloudwatch_logs.types.delivery.Delivery"]
    """<p>A structure that contains information about the delivery.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDeliveryResponse:
    out: GetDeliveryResponse = {}  # type: ignore[typeddict-item]
    if data.get("delivery") is not None:
        import capo_cloudwatch_logs.types.delivery

        out["delivery"] = capo_cloudwatch_logs.types.delivery._deserialize_aws_json_1_1(
            data["delivery"]
        )
    return out

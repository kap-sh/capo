"""Generated from Smithy shape ``com.amazonaws.costexplorer#Subscriber``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.subscriber_address
    import capo_cost_explorer.types.subscriber_status
    import capo_cost_explorer.types.subscriber_type


class Subscriber(TypedDict, closed=True):
    address: NotRequired[
        "capo_cost_explorer.types.subscriber_address.SubscriberAddress"
    ]
    """<p>The email address or SNS Amazon Resource Name (ARN). This depends on the <code>Type</code>. </p>"""
    type: NotRequired["capo_cost_explorer.types.subscriber_type.SubscriberType"]
    """<p>The notification delivery channel. </p>"""
    status: NotRequired["capo_cost_explorer.types.subscriber_status.SubscriberStatus"]
    """<p>Indicates if the subscriber accepts the notifications. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Subscriber) -> dict:
    out: dict = {}
    if "address" in value:
        out["Address"] = value["address"]
    if "type" in value:
        import capo_cost_explorer.types.subscriber_type

        out["Type"] = capo_cost_explorer.types.subscriber_type._serialize_aws_json_1_1(
            value["type"]
        )
    if "status" in value:
        import capo_cost_explorer.types.subscriber_status

        out["Status"] = (
            capo_cost_explorer.types.subscriber_status._serialize_aws_json_1_1(
                value["status"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> Subscriber:
    out: Subscriber = {}  # type: ignore[typeddict-item]
    if data.get("Address") is not None:
        out["address"] = data["Address"]
    if data.get("Type") is not None:
        import capo_cost_explorer.types.subscriber_type

        out["type"] = (
            capo_cost_explorer.types.subscriber_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("Status") is not None:
        import capo_cost_explorer.types.subscriber_status

        out["status"] = (
            capo_cost_explorer.types.subscriber_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out

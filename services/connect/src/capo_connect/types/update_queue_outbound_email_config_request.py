"""Generated from Smithy shape ``com.amazonaws.connect#UpdateQueueOutboundEmailConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.outbound_email_config
    import capo_connect.types.queue_id


class UpdateQueueOutboundEmailConfigRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    queue_id: "capo_connect.types.queue_id.QueueId"
    """<p>The identifier for the queue.</p>"""
    outbound_email_config: (
        "capo_connect.types.outbound_email_config.OutboundEmailConfig"
    )
    """<p>The outbound email address ID for a specified queue.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateQueueOutboundEmailConfigRequest) -> dict:
    out: dict = {}
    import capo_connect.types.outbound_email_config

    out["OutboundEmailConfig"] = (
        capo_connect.types.outbound_email_config._serialize_json(
            value["outbound_email_config"]
        )
    )
    return out

"""Generated from Smithy shape ``com.amazonaws.connect#UpdateRoutingProfileQueuesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.routing_profile_id
    import capo_connect.types.routing_profile_queue_config_list


class UpdateRoutingProfileQueuesRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    routing_profile_id: "capo_connect.types.routing_profile_id.RoutingProfileId"
    """<p>The identifier of the routing profile.</p>"""
    queue_configs: "capo_connect.types.routing_profile_queue_config_list.RoutingProfileQueueConfigList"
    """<p>The queues to be updated for this routing profile. Queues must first be associated to the routing profile. You can do this using AssociateRoutingProfileQueues.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateRoutingProfileQueuesRequest) -> dict:
    out: dict = {}
    import capo_connect.types.routing_profile_queue_config_list

    out["QueueConfigs"] = (
        capo_connect.types.routing_profile_queue_config_list._serialize_json(
            value["queue_configs"]
        )
    )
    return out

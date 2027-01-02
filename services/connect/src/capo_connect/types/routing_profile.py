"""Generated from Smithy shape ``com.amazonaws.connect#RoutingProfile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_availability_timer
    import capo_connect.types.arn
    import capo_connect.types.associated_queue_id_list
    import capo_connect.types.boolean
    import capo_connect.types.instance_id
    import capo_connect.types.long
    import capo_connect.types.media_concurrencies
    import capo_connect.types.queue_id
    import capo_connect.types.region_name
    import capo_connect.types.routing_profile_description
    import capo_connect.types.routing_profile_id
    import capo_connect.types.routing_profile_name
    import capo_connect.types.tag_map
    import capo_connect.types.timestamp


class RoutingProfile(TypedDict, closed=True):
    instance_id: NotRequired["capo_connect.types.instance_id.InstanceId"]
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    name: NotRequired["capo_connect.types.routing_profile_name.RoutingProfileName"]
    """<p>The name of the routing profile.</p>"""
    routing_profile_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the routing profile.</p>"""
    routing_profile_id: NotRequired[
        "capo_connect.types.routing_profile_id.RoutingProfileId"
    ]
    """<p>The identifier of the routing profile.</p>"""
    description: NotRequired[
        "capo_connect.types.routing_profile_description.RoutingProfileDescription"
    ]
    """<p>The description of the routing profile.</p>"""
    media_concurrencies: NotRequired[
        "capo_connect.types.media_concurrencies.MediaConcurrencies"
    ]
    """<p>The channels agents can handle in the Contact Control Panel (CCP) for this routing profile.</p>"""
    default_outbound_queue_id: NotRequired["capo_connect.types.queue_id.QueueId"]
    """<p>The identifier of the default outbound queue for this routing profile.</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1", "key2":"value2"} }.</p>"""
    number_of_associated_queues: NotRequired["capo_connect.types.long.Long"]
    """<p>The number of associated queues in routing profile.</p>"""
    number_of_associated_manual_assignment_queues: NotRequired[
        "capo_connect.types.long.Long"
    ]
    """<p>The number of associated manual assignment queues in routing profile.</p>"""
    number_of_associated_users: NotRequired["capo_connect.types.long.Long"]
    """<p>The number of associated users in routing profile.</p>"""
    agent_availability_timer: NotRequired[
        "capo_connect.types.agent_availability_timer.AgentAvailabilityTimer"
    ]
    """<p>Whether agents with this routing profile will have their routing order calculated based on <i>time since their last inbound contact</i> or <i>longest idle time</i>. </p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when this resource was last modified.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region where this resource was last modified.</p>"""
    is_default: "capo_connect.types.boolean.Boolean"
    """<p>Whether this a default routing profile.</p>"""
    associated_queue_ids: NotRequired[
        "capo_connect.types.associated_queue_id_list.AssociatedQueueIdList"
    ]
    """<p>The IDs of the associated queue.</p>"""
    associated_manual_assignment_queue_ids: NotRequired[
        "capo_connect.types.associated_queue_id_list.AssociatedQueueIdList"
    ]
    """<p>The IDs of the associated manual assignment queues.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoutingProfile:
    out: RoutingProfile = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("RoutingProfileArn") is not None:
        out["routing_profile_arn"] = data["RoutingProfileArn"]
    if data.get("RoutingProfileId") is not None:
        out["routing_profile_id"] = data["RoutingProfileId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("MediaConcurrencies") is not None:
        import capo_connect.types.media_concurrencies

        out["media_concurrencies"] = (
            capo_connect.types.media_concurrencies._deserialize_json(
                data["MediaConcurrencies"]
            )
        )
    if data.get("DefaultOutboundQueueId") is not None:
        out["default_outbound_queue_id"] = data["DefaultOutboundQueueId"]
    if data.get("Tags") is not None:
        import capo_connect.types.tag_map

        out["tags"] = capo_connect.types.tag_map._deserialize_json(data["Tags"])
    if data.get("NumberOfAssociatedQueues") is not None:
        out["number_of_associated_queues"] = data["NumberOfAssociatedQueues"]
    if data.get("NumberOfAssociatedManualAssignmentQueues") is not None:
        out["number_of_associated_manual_assignment_queues"] = data[
            "NumberOfAssociatedManualAssignmentQueues"
        ]
    if data.get("NumberOfAssociatedUsers") is not None:
        out["number_of_associated_users"] = data["NumberOfAssociatedUsers"]
    if data.get("AgentAvailabilityTimer") is not None:
        import capo_connect.types.agent_availability_timer

        out["agent_availability_timer"] = (
            capo_connect.types.agent_availability_timer._deserialize_json(
                data["AgentAvailabilityTimer"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    if data.get("IsDefault") is not None:
        out["is_default"] = data["IsDefault"]
    else:
        out["is_default"] = False
    if data.get("AssociatedQueueIds") is not None:
        import capo_connect.types.associated_queue_id_list

        out["associated_queue_ids"] = (
            capo_connect.types.associated_queue_id_list._deserialize_json(
                data["AssociatedQueueIds"]
            )
        )
    if data.get("AssociatedManualAssignmentQueueIds") is not None:
        import capo_connect.types.associated_queue_id_list

        out["associated_manual_assignment_queue_ids"] = (
            capo_connect.types.associated_queue_id_list._deserialize_json(
                data["AssociatedManualAssignmentQueueIds"]
            )
        )
    return out

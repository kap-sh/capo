"""Generated from Smithy shape ``com.amazonaws.eventbridge#Endpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.endpoint_arn
    import capo_eventbridge.types.endpoint_description
    import capo_eventbridge.types.endpoint_event_bus_list
    import capo_eventbridge.types.endpoint_id
    import capo_eventbridge.types.endpoint_name
    import capo_eventbridge.types.endpoint_state
    import capo_eventbridge.types.endpoint_state_reason
    import capo_eventbridge.types.endpoint_url
    import capo_eventbridge.types.iam_role_arn
    import capo_eventbridge.types.replication_config
    import capo_eventbridge.types.routing_config
    import capo_eventbridge.types.timestamp


class Endpoint(TypedDict, closed=True):
    name: NotRequired["capo_eventbridge.types.endpoint_name.EndpointName"]
    """<p>The name of the endpoint.</p>"""
    description: NotRequired[
        "capo_eventbridge.types.endpoint_description.EndpointDescription"
    ]
    """<p>A description for the endpoint.</p>"""
    arn: NotRequired["capo_eventbridge.types.endpoint_arn.EndpointArn"]
    """<p>The ARN of the endpoint.</p>"""
    routing_config: NotRequired["capo_eventbridge.types.routing_config.RoutingConfig"]
    """<p>The routing configuration of the endpoint.</p>"""
    replication_config: NotRequired[
        "capo_eventbridge.types.replication_config.ReplicationConfig"
    ]
    """<p>Whether event replication was enabled or disabled for this endpoint. The default state is <code>ENABLED</code> which means you must supply a <code>RoleArn</code>. If you don't have a <code>RoleArn</code> or you don't want event replication enabled, set the state to <code>DISABLED</code>.</p>"""
    event_buses: NotRequired[
        "capo_eventbridge.types.endpoint_event_bus_list.EndpointEventBusList"
    ]
    """<p>The event buses being used by the endpoint.</p>"""
    role_arn: NotRequired["capo_eventbridge.types.iam_role_arn.IamRoleArn"]
    """<p>The ARN of the role used by event replication for the endpoint.</p>"""
    endpoint_id: NotRequired["capo_eventbridge.types.endpoint_id.EndpointId"]
    """<p>The URL subdomain of the endpoint. For example, if the URL for Endpoint is https://abcde.veo.endpoints.event.amazonaws.com, then the EndpointId is <code>abcde.veo</code>.</p>"""
    endpoint_url: NotRequired["capo_eventbridge.types.endpoint_url.EndpointUrl"]
    """<p>The URL of the endpoint.</p>"""
    state: NotRequired["capo_eventbridge.types.endpoint_state.EndpointState"]
    """<p>The current state of the endpoint.</p>"""
    state_reason: NotRequired[
        "capo_eventbridge.types.endpoint_state_reason.EndpointStateReason"
    ]
    """<p>The reason the endpoint is in its current state.</p>"""
    creation_time: NotRequired["capo_eventbridge.types.timestamp.Timestamp"]
    """<p>The time the endpoint was created.</p>"""
    last_modified_time: NotRequired["capo_eventbridge.types.timestamp.Timestamp"]
    """<p>The last time the endpoint was modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Endpoint:
    out: Endpoint = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("RoutingConfig") is not None:
        import capo_eventbridge.types.routing_config

        out["routing_config"] = (
            capo_eventbridge.types.routing_config._deserialize_aws_json_1_1(
                data["RoutingConfig"]
            )
        )
    if data.get("ReplicationConfig") is not None:
        import capo_eventbridge.types.replication_config

        out["replication_config"] = (
            capo_eventbridge.types.replication_config._deserialize_aws_json_1_1(
                data["ReplicationConfig"]
            )
        )
    if data.get("EventBuses") is not None:
        import capo_eventbridge.types.endpoint_event_bus_list

        out["event_buses"] = (
            capo_eventbridge.types.endpoint_event_bus_list._deserialize_aws_json_1_1(
                data["EventBuses"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("EndpointId") is not None:
        out["endpoint_id"] = data["EndpointId"]
    if data.get("EndpointUrl") is not None:
        out["endpoint_url"] = data["EndpointUrl"]
    if data.get("State") is not None:
        import capo_eventbridge.types.endpoint_state

        out["state"] = capo_eventbridge.types.endpoint_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("CreationTime") is not None:
        import capo_eventbridge.types.timestamp

        out["creation_time"] = (
            capo_eventbridge.types.timestamp._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_eventbridge.types.timestamp

        out["last_modified_time"] = (
            capo_eventbridge.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out

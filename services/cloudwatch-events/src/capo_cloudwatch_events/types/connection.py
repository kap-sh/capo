"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#Connection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.connection_arn
    import capo_cloudwatch_events.types.connection_authorization_type
    import capo_cloudwatch_events.types.connection_name
    import capo_cloudwatch_events.types.connection_state
    import capo_cloudwatch_events.types.connection_state_reason
    import capo_cloudwatch_events.types.timestamp


class Connection(TypedDict, closed=True):
    connection_arn: NotRequired[
        "capo_cloudwatch_events.types.connection_arn.ConnectionArn"
    ]
    """<p>The ARN of the connection.</p>"""
    name: NotRequired["capo_cloudwatch_events.types.connection_name.ConnectionName"]
    """<p>The name of the connection.</p>"""
    connection_state: NotRequired[
        "capo_cloudwatch_events.types.connection_state.ConnectionState"
    ]
    """<p>The state of the connection.</p>"""
    state_reason: NotRequired[
        "capo_cloudwatch_events.types.connection_state_reason.ConnectionStateReason"
    ]
    """<p>The reason that the connection is in the connection state.</p>"""
    authorization_type: NotRequired[
        "capo_cloudwatch_events.types.connection_authorization_type.ConnectionAuthorizationType"
    ]
    """<p>The authorization type specified for the connection.</p>"""
    creation_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time that the connection was created.</p>"""
    last_modified_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time that the connection was last modified.</p>"""
    last_authorized_time: NotRequired[
        "capo_cloudwatch_events.types.timestamp.Timestamp"
    ]
    """<p>A time stamp for the time that the connection was last authorized.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Connection:
    out: Connection = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionArn") is not None:
        out["connection_arn"] = data["ConnectionArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ConnectionState") is not None:
        import capo_cloudwatch_events.types.connection_state

        out["connection_state"] = (
            capo_cloudwatch_events.types.connection_state._deserialize_aws_json_1_1(
                data["ConnectionState"]
            )
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("AuthorizationType") is not None:
        import capo_cloudwatch_events.types.connection_authorization_type

        out["authorization_type"] = (
            capo_cloudwatch_events.types.connection_authorization_type._deserialize_aws_json_1_1(
                data["AuthorizationType"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_cloudwatch_events.types.timestamp

        out["creation_time"] = (
            capo_cloudwatch_events.types.timestamp._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_cloudwatch_events.types.timestamp

        out["last_modified_time"] = (
            capo_cloudwatch_events.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("LastAuthorizedTime") is not None:
        import capo_cloudwatch_events.types.timestamp

        out["last_authorized_time"] = (
            capo_cloudwatch_events.types.timestamp._deserialize_aws_json_1_1(
                data["LastAuthorizedTime"]
            )
        )
    return out

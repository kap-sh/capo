"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#DeauthorizeConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.connection_arn
    import capo_cloudwatch_events.types.connection_state
    import capo_cloudwatch_events.types.timestamp


class DeauthorizeConnectionResponse(TypedDict, closed=True):
    connection_arn: NotRequired[
        "capo_cloudwatch_events.types.connection_arn.ConnectionArn"
    ]
    """<p>The ARN of the connection that authorization was removed from.</p>"""
    connection_state: NotRequired[
        "capo_cloudwatch_events.types.connection_state.ConnectionState"
    ]
    """<p>The state of the connection.</p>"""
    creation_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time that the connection was created.</p>"""
    last_modified_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time that the connection was last updated.</p>"""
    last_authorized_time: NotRequired[
        "capo_cloudwatch_events.types.timestamp.Timestamp"
    ]
    """<p>A time stamp for the time that the connection was last authorized.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeauthorizeConnectionResponse:
    out: DeauthorizeConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionArn") is not None:
        out["connection_arn"] = data["ConnectionArn"]
    if data.get("ConnectionState") is not None:
        import capo_cloudwatch_events.types.connection_state

        out["connection_state"] = (
            capo_cloudwatch_events.types.connection_state._deserialize_aws_json_1_1(
                data["ConnectionState"]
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

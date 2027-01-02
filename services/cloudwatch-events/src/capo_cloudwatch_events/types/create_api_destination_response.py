"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#CreateApiDestinationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.api_destination_arn
    import capo_cloudwatch_events.types.api_destination_state
    import capo_cloudwatch_events.types.timestamp


class CreateApiDestinationResponse(TypedDict, closed=True):
    api_destination_arn: NotRequired[
        "capo_cloudwatch_events.types.api_destination_arn.ApiDestinationArn"
    ]
    """<p>The ARN of the API destination that was created by the request.</p>"""
    api_destination_state: NotRequired[
        "capo_cloudwatch_events.types.api_destination_state.ApiDestinationState"
    ]
    """<p>The state of the API destination that was created by the request.</p>"""
    creation_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp indicating the time that the API destination was created.</p>"""
    last_modified_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp indicating the time that the API destination was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateApiDestinationResponse:
    out: CreateApiDestinationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApiDestinationArn") is not None:
        out["api_destination_arn"] = data["ApiDestinationArn"]
    if data.get("ApiDestinationState") is not None:
        import capo_cloudwatch_events.types.api_destination_state

        out["api_destination_state"] = (
            capo_cloudwatch_events.types.api_destination_state._deserialize_aws_json_1_1(
                data["ApiDestinationState"]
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
    return out

"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#DescribeApiDestinationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.api_destination_arn
    import capo_cloudwatch_events.types.api_destination_description
    import capo_cloudwatch_events.types.api_destination_http_method
    import capo_cloudwatch_events.types.api_destination_invocation_rate_limit_per_second
    import capo_cloudwatch_events.types.api_destination_name
    import capo_cloudwatch_events.types.api_destination_state
    import capo_cloudwatch_events.types.connection_arn
    import capo_cloudwatch_events.types.https_endpoint
    import capo_cloudwatch_events.types.timestamp


class DescribeApiDestinationResponse(TypedDict, closed=True):
    api_destination_arn: NotRequired[
        "capo_cloudwatch_events.types.api_destination_arn.ApiDestinationArn"
    ]
    """<p>The ARN of the API destination retrieved.</p>"""
    name: NotRequired[
        "capo_cloudwatch_events.types.api_destination_name.ApiDestinationName"
    ]
    """<p>The name of the API destination retrieved.</p>"""
    description: NotRequired[
        "capo_cloudwatch_events.types.api_destination_description.ApiDestinationDescription"
    ]
    """<p>The description for the API destination retrieved.</p>"""
    api_destination_state: NotRequired[
        "capo_cloudwatch_events.types.api_destination_state.ApiDestinationState"
    ]
    """<p>The state of the API destination retrieved.</p>"""
    connection_arn: NotRequired[
        "capo_cloudwatch_events.types.connection_arn.ConnectionArn"
    ]
    """<p>The ARN of the connection specified for the API destination retrieved.</p>"""
    invocation_endpoint: NotRequired[
        "capo_cloudwatch_events.types.https_endpoint.HttpsEndpoint"
    ]
    """<p>The URL to use to connect to the HTTP endpoint.</p>"""
    http_method: NotRequired[
        "capo_cloudwatch_events.types.api_destination_http_method.ApiDestinationHttpMethod"
    ]
    """<p>The method to use to connect to the HTTP endpoint.</p>"""
    invocation_rate_limit_per_second: NotRequired[
        "capo_cloudwatch_events.types.api_destination_invocation_rate_limit_per_second.ApiDestinationInvocationRateLimitPerSecond"
    ]
    """<p>The maximum number of invocations per second to specified for the API destination. Note that if you set the invocation rate maximum to a value lower the rate necessary to send all events received on to the destination HTTP endpoint, some events may not be delivered within the 24-hour retry window. If you plan to set the rate lower than the rate necessary to deliver all events, consider using a dead-letter queue to catch events that are not delivered within 24 hours.</p>"""
    creation_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time that the API destination was created.</p>"""
    last_modified_time: NotRequired["capo_cloudwatch_events.types.timestamp.Timestamp"]
    """<p>A time stamp for the time that the API destination was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeApiDestinationResponse:
    out: DescribeApiDestinationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApiDestinationArn") is not None:
        out["api_destination_arn"] = data["ApiDestinationArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ApiDestinationState") is not None:
        import capo_cloudwatch_events.types.api_destination_state

        out["api_destination_state"] = (
            capo_cloudwatch_events.types.api_destination_state._deserialize_aws_json_1_1(
                data["ApiDestinationState"]
            )
        )
    if data.get("ConnectionArn") is not None:
        out["connection_arn"] = data["ConnectionArn"]
    if data.get("InvocationEndpoint") is not None:
        out["invocation_endpoint"] = data["InvocationEndpoint"]
    if data.get("HttpMethod") is not None:
        import capo_cloudwatch_events.types.api_destination_http_method

        out["http_method"] = (
            capo_cloudwatch_events.types.api_destination_http_method._deserialize_aws_json_1_1(
                data["HttpMethod"]
            )
        )
    if data.get("InvocationRateLimitPerSecond") is not None:
        out["invocation_rate_limit_per_second"] = data["InvocationRateLimitPerSecond"]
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

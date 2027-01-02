"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#ListStreamsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.stream_arn_token
    import capo_keyspacesstreams.types.stream_list


class ListStreamsOutput(TypedDict, closed=True):
    streams: NotRequired["capo_keyspacesstreams.types.stream_list.StreamList"]
    """<p> An array of stream objects, each containing summary information about a stream including its ARN, status, and associated table information. This list includes all streams that match the request criteria. </p>"""
    next_token: NotRequired[
        "capo_keyspacesstreams.types.stream_arn_token.StreamArnToken"
    ]
    """<p> A pagination token that can be used in a subsequent <code>ListStreams</code> request. This token is returned if the response contains more streams than can be returned in a single response based on the <code>maxResults</code> parameter. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListStreamsOutput:
    out: ListStreamsOutput = {}  # type: ignore[typeddict-item]
    if data.get("streams") is not None:
        import capo_keyspacesstreams.types.stream_list

        out["streams"] = (
            capo_keyspacesstreams.types.stream_list._deserialize_aws_json_1_0(
                data["streams"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

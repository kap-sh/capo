"""Generated from Smithy shape ``com.amazonaws.rekognition#ListStreamProcessorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.pagination_token
    import capo_rekognition.types.stream_processor_list


class ListStreamProcessorsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_rekognition.types.pagination_token.PaginationToken"]
    """<p>If the response is truncated, Amazon Rekognition Video returns this token that you can use in the subsequent request to retrieve the next set of stream processors. </p>"""
    stream_processors: NotRequired[
        "capo_rekognition.types.stream_processor_list.StreamProcessorList"
    ]
    """<p>List of stream processors that you have created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListStreamProcessorsResponse:
    out: ListStreamProcessorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("StreamProcessors") is not None:
        import capo_rekognition.types.stream_processor_list

        out["stream_processors"] = (
            capo_rekognition.types.stream_processor_list._deserialize_aws_json_1_1(
                data["StreamProcessors"]
            )
        )
    return out

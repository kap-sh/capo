"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ListMediaPipelineKinesisVideoStreamPoolsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.result_max
    import capo_chime_sdk_media_pipelines.types.string


class ListMediaPipelineKinesisVideoStreamPoolsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_chime_sdk_media_pipelines.types.string.String"]
    """<p>The token used to return the next page of results. </p>"""
    max_results: NotRequired[
        "capo_chime_sdk_media_pipelines.types.result_max.ResultMax"
    ]
    """<p>The maximum number of results to return in a single call.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListMediaPipelineKinesisVideoStreamPoolsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListMediaPipelineKinesisVideoStreamPoolsRequest:
    out: ListMediaPipelineKinesisVideoStreamPoolsRequest = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out

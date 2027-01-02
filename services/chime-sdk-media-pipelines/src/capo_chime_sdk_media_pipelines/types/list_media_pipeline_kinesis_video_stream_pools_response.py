"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ListMediaPipelineKinesisVideoStreamPoolsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary_list
    import capo_chime_sdk_media_pipelines.types.string


class ListMediaPipelineKinesisVideoStreamPoolsResponse(TypedDict, closed=True):
    kinesis_video_stream_pools: NotRequired[
        "capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary_list.KinesisVideoStreamPoolSummaryList"
    ]
    """<p>The list of video stream pools.</p>"""
    next_token: NotRequired["capo_chime_sdk_media_pipelines.types.string.String"]
    """<p>The token used to return the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMediaPipelineKinesisVideoStreamPoolsResponse:
    out: ListMediaPipelineKinesisVideoStreamPoolsResponse = {}  # type: ignore[typeddict-item]
    if data.get("KinesisVideoStreamPools") is not None:
        import capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary_list

        out["kinesis_video_stream_pools"] = (
            capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary_list._deserialize_json(
                data["KinesisVideoStreamPools"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(
    value: ListMediaPipelineKinesisVideoStreamPoolsResponse,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "kinesis_video_stream_pools" in value:
        import capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary_list

        out["kinesis_video_stream_pools"] = (
            capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary_list._redact_sensitive(
                value["kinesis_video_stream_pools"]
            )
        )
    return out

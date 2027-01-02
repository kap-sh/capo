"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#KinesisVideoStreamPoolSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary

KinesisVideoStreamPoolSummaryList: TypeAlias = list[
    "capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary.KinesisVideoStreamPoolSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KinesisVideoStreamPoolSummaryList:
    import capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary

    out: KinesisVideoStreamPoolSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: KinesisVideoStreamPoolSummaryList) -> list[Any]:
    import capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary

    return [
        capo_chime_sdk_media_pipelines.types.kinesis_video_stream_pool_summary._redact_sensitive(
            item
        )
        for item in value
    ]

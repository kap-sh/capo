"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#MediaCapturePipelineSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.media_capture_pipeline_summary

MediaCapturePipelineSummaryList: TypeAlias = list[
    "capo_chime_sdk_media_pipelines.types.media_capture_pipeline_summary.MediaCapturePipelineSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MediaCapturePipelineSummaryList:
    import capo_chime_sdk_media_pipelines.types.media_capture_pipeline_summary

    out: MediaCapturePipelineSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_media_pipelines.types.media_capture_pipeline_summary._deserialize_json(
                item
            )
        )
    return out

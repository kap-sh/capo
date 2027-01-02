"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ListMediaCapturePipelinesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.media_capture_pipeline_summary_list
    import capo_chime_sdk_media_pipelines.types.string


class ListMediaCapturePipelinesResponse(TypedDict, closed=True):
    media_capture_pipelines: NotRequired[
        "capo_chime_sdk_media_pipelines.types.media_capture_pipeline_summary_list.MediaCapturePipelineSummaryList"
    ]
    """<p>The media pipeline objects in the list.</p>"""
    next_token: NotRequired["capo_chime_sdk_media_pipelines.types.string.String"]
    """<p>The token used to retrieve the next page of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMediaCapturePipelinesResponse:
    out: ListMediaCapturePipelinesResponse = {}  # type: ignore[typeddict-item]
    if data.get("MediaCapturePipelines") is not None:
        import capo_chime_sdk_media_pipelines.types.media_capture_pipeline_summary_list

        out["media_capture_pipelines"] = (
            capo_chime_sdk_media_pipelines.types.media_capture_pipeline_summary_list._deserialize_json(
                data["MediaCapturePipelines"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

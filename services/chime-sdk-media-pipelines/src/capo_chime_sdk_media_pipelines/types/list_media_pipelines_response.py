"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ListMediaPipelinesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.media_pipeline_list
    import capo_chime_sdk_media_pipelines.types.string


class ListMediaPipelinesResponse(TypedDict, closed=True):
    media_pipelines: NotRequired[
        "capo_chime_sdk_media_pipelines.types.media_pipeline_list.MediaPipelineList"
    ]
    """<p>The media pipeline objects in the list.</p>"""
    next_token: NotRequired["capo_chime_sdk_media_pipelines.types.string.String"]
    """<p>The token used to retrieve the next page of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMediaPipelinesResponse:
    out: ListMediaPipelinesResponse = {}  # type: ignore[typeddict-item]
    if data.get("MediaPipelines") is not None:
        import capo_chime_sdk_media_pipelines.types.media_pipeline_list

        out["media_pipelines"] = (
            capo_chime_sdk_media_pipelines.types.media_pipeline_list._deserialize_json(
                data["MediaPipelines"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

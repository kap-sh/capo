"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#UpdatePipelineNotificationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.pipeline


class UpdatePipelineNotificationsResponse(TypedDict, closed=True):
    pipeline: NotRequired["capo_elastic_transcoder.types.pipeline.Pipeline"]
    """<p>A section of the response body that provides information about the pipeline associated with this notification.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdatePipelineNotificationsResponse:
    out: UpdatePipelineNotificationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Pipeline") is not None:
        import capo_elastic_transcoder.types.pipeline

        out["pipeline"] = capo_elastic_transcoder.types.pipeline._deserialize_json(
            data["Pipeline"]
        )
    return out

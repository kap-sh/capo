"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetImagePipelineResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_pipeline
    import capo_imagebuilder.types.non_empty_string


class GetImagePipelineResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    image_pipeline: NotRequired["capo_imagebuilder.types.image_pipeline.ImagePipeline"]
    """<p>The image pipeline object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetImagePipelineResponse:
    out: GetImagePipelineResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("imagePipeline") is not None:
        import capo_imagebuilder.types.image_pipeline

        out["image_pipeline"] = (
            capo_imagebuilder.types.image_pipeline._deserialize_json(
                data["imagePipeline"]
            )
        )
    return out

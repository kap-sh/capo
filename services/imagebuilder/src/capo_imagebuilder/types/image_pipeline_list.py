"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImagePipelineList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_pipeline

ImagePipelineList: TypeAlias = list[
    "capo_imagebuilder.types.image_pipeline.ImagePipeline"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImagePipelineList:
    import capo_imagebuilder.types.image_pipeline

    out: ImagePipelineList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.image_pipeline._deserialize_json(item))
    return out

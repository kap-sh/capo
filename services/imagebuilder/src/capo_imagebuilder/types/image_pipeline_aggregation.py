"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImagePipelineAggregation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_pipeline_arn
    import capo_imagebuilder.types.severity_counts


class ImagePipelineAggregation(TypedDict, closed=True):
    image_pipeline_arn: NotRequired[
        "capo_imagebuilder.types.image_pipeline_arn.ImagePipelineArn"
    ]
    """<p>The Amazon Resource Name (ARN) that identifies the image pipeline for this aggregation.</p>"""
    severity_counts: NotRequired[
        "capo_imagebuilder.types.severity_counts.SeverityCounts"
    ]
    """<p>Counts by severity level for medium severity and higher level findings, plus a total for all of the findings for the specified image pipeline.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImagePipelineAggregation:
    out: ImagePipelineAggregation = {}  # type: ignore[typeddict-item]
    if data.get("imagePipelineArn") is not None:
        out["image_pipeline_arn"] = data["imagePipelineArn"]
    if data.get("severityCounts") is not None:
        import capo_imagebuilder.types.severity_counts

        out["severity_counts"] = (
            capo_imagebuilder.types.severity_counts._deserialize_json(
                data["severityCounts"]
            )
        )
    return out

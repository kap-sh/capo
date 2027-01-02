"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImageAggregation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_build_version_arn
    import capo_imagebuilder.types.severity_counts


class ImageAggregation(TypedDict, closed=True):
    image_build_version_arn: NotRequired[
        "capo_imagebuilder.types.image_build_version_arn.ImageBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) that identifies the image for this aggregation.</p>"""
    severity_counts: NotRequired[
        "capo_imagebuilder.types.severity_counts.SeverityCounts"
    ]
    """<p>Counts by severity level for medium severity and higher level findings, plus a total for all of the findings for the specified image.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImageAggregation:
    out: ImageAggregation = {}  # type: ignore[typeddict-item]
    if data.get("imageBuildVersionArn") is not None:
        out["image_build_version_arn"] = data["imageBuildVersionArn"]
    if data.get("severityCounts") is not None:
        import capo_imagebuilder.types.severity_counts

        out["severity_counts"] = (
            capo_imagebuilder.types.severity_counts._deserialize_json(
                data["severityCounts"]
            )
        )
    return out

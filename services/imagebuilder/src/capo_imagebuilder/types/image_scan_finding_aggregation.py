"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImageScanFindingAggregation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.account_aggregation
    import capo_imagebuilder.types.image_aggregation
    import capo_imagebuilder.types.image_pipeline_aggregation
    import capo_imagebuilder.types.vulnerability_id_aggregation


class ImageScanFindingAggregation(TypedDict, closed=True):
    account_aggregation: NotRequired[
        "capo_imagebuilder.types.account_aggregation.AccountAggregation"
    ]
    """<p>Returns an object that contains severity counts based on an account ID.</p>"""
    image_aggregation: NotRequired[
        "capo_imagebuilder.types.image_aggregation.ImageAggregation"
    ]
    """<p>Returns an object that contains severity counts based on the Amazon Resource Name (ARN) for a specific image.</p>"""
    image_pipeline_aggregation: NotRequired[
        "capo_imagebuilder.types.image_pipeline_aggregation.ImagePipelineAggregation"
    ]
    """<p>Returns an object that contains severity counts based on an image pipeline ARN.</p>"""
    vulnerability_id_aggregation: NotRequired[
        "capo_imagebuilder.types.vulnerability_id_aggregation.VulnerabilityIdAggregation"
    ]
    """<p>Returns an object that contains severity counts based on vulnerability ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImageScanFindingAggregation:
    out: ImageScanFindingAggregation = {}  # type: ignore[typeddict-item]
    if data.get("accountAggregation") is not None:
        import capo_imagebuilder.types.account_aggregation

        out["account_aggregation"] = (
            capo_imagebuilder.types.account_aggregation._deserialize_json(
                data["accountAggregation"]
            )
        )
    if data.get("imageAggregation") is not None:
        import capo_imagebuilder.types.image_aggregation

        out["image_aggregation"] = (
            capo_imagebuilder.types.image_aggregation._deserialize_json(
                data["imageAggregation"]
            )
        )
    if data.get("imagePipelineAggregation") is not None:
        import capo_imagebuilder.types.image_pipeline_aggregation

        out["image_pipeline_aggregation"] = (
            capo_imagebuilder.types.image_pipeline_aggregation._deserialize_json(
                data["imagePipelineAggregation"]
            )
        )
    if data.get("vulnerabilityIdAggregation") is not None:
        import capo_imagebuilder.types.vulnerability_id_aggregation

        out["vulnerability_id_aggregation"] = (
            capo_imagebuilder.types.vulnerability_id_aggregation._deserialize_json(
                data["vulnerabilityIdAggregation"]
            )
        )
    return out

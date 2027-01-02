"""Generated from Smithy shape ``com.amazonaws.ecr#LifecyclePolicyPreviewSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.image_count
    import capo_ecr.types.transitioning_image_total_counts


class LifecyclePolicyPreviewSummary(TypedDict, closed=True):
    expiring_image_total_count: NotRequired["capo_ecr.types.image_count.ImageCount"]
    """<p>The number of expiring images.</p>"""
    transitioning_image_total_counts: NotRequired[
        "capo_ecr.types.transitioning_image_total_counts.TransitioningImageTotalCounts"
    ]
    """<p>The total count of images that will be transitioned to each storage class. This field is only present if at least one image will be transitoned in the summary.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LifecyclePolicyPreviewSummary:
    out: LifecyclePolicyPreviewSummary = {}  # type: ignore[typeddict-item]
    if data.get("expiringImageTotalCount") is not None:
        out["expiring_image_total_count"] = data["expiringImageTotalCount"]
    if data.get("transitioningImageTotalCounts") is not None:
        import capo_ecr.types.transitioning_image_total_counts

        out["transitioning_image_total_counts"] = (
            capo_ecr.types.transitioning_image_total_counts._deserialize_aws_json_1_1(
                data["transitioningImageTotalCounts"]
            )
        )
    return out

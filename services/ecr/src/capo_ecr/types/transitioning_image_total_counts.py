"""Generated from Smithy shape ``com.amazonaws.ecr#TransitioningImageTotalCounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.transitioning_image_total_count

TransitioningImageTotalCounts: TypeAlias = list[
    "capo_ecr.types.transitioning_image_total_count.TransitioningImageTotalCount"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TransitioningImageTotalCounts:
    import capo_ecr.types.transitioning_image_total_count

    out: TransitioningImageTotalCounts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr.types.transitioning_image_total_count._deserialize_aws_json_1_1(
                item
            )
        )
    return out

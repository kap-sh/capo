"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#FilterLifeCycleReviewStatus``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.review_status

FilterLifeCycleReviewStatus: TypeAlias = list[
    "capo_partnercentral_selling.types.review_status.ReviewStatus"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterLifeCycleReviewStatus) -> list:
    import capo_partnercentral_selling.types.review_status

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.review_status._serialize_aws_json_1_0(
                item
            )
        )
    return out

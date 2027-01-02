"""Generated from Smithy shape ``com.amazonaws.personalize#Recommenders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.recommender_summary

Recommenders: TypeAlias = list[
    "capo_personalize.types.recommender_summary.RecommenderSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Recommenders:
    import capo_personalize.types.recommender_summary

    out: Recommenders = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.recommender_summary._deserialize_aws_json_1_1(item)
        )
    return out

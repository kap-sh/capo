"""Generated from Smithy shape ``com.amazonaws.kendra#FeaturedResultsItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.featured_results_item

FeaturedResultsItemList: TypeAlias = list[
    "capo_kendra.types.featured_results_item.FeaturedResultsItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FeaturedResultsItemList:
    import capo_kendra.types.featured_results_item

    out: FeaturedResultsItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.featured_results_item._deserialize_aws_json_1_1(item)
        )
    return out

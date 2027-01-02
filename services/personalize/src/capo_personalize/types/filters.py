"""Generated from Smithy shape ``com.amazonaws.personalize#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.filter_summary

Filters: TypeAlias = list["capo_personalize.types.filter_summary.FilterSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Filters:
    import capo_personalize.types.filter_summary

    out: Filters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.filter_summary._deserialize_aws_json_1_1(item)
        )
    return out

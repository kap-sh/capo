"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemRelatedItemsFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.ops_item_related_items_filter_value

OpsItemRelatedItemsFilterValues: TypeAlias = list[
    "capo_ssm.types.ops_item_related_items_filter_value.OpsItemRelatedItemsFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsItemRelatedItemsFilterValues) -> list:
    return list(value)

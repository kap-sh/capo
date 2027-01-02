"""Generated from Smithy shape ``com.amazonaws.costexplorer#DimensionValuesWithAttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.dimension_values_with_attributes

DimensionValuesWithAttributesList: TypeAlias = list[
    "capo_cost_explorer.types.dimension_values_with_attributes.DimensionValuesWithAttributes"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DimensionValuesWithAttributesList:
    import capo_cost_explorer.types.dimension_values_with_attributes

    out: DimensionValuesWithAttributesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.dimension_values_with_attributes._deserialize_aws_json_1_1(
                item
            )
        )
    return out

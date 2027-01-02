"""Generated from Smithy shape ``com.amazonaws.budgets#CostFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.dimension_values
    import capo_budgets.types.generic_string

CostFilters: TypeAlias = dict[
    "capo_budgets.types.generic_string.GenericString",
    "capo_budgets.types.dimension_values.DimensionValues",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: CostFilters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_budgets.types.dimension_values

        out[key] = capo_budgets.types.dimension_values._serialize_aws_json_1_1(value)
    return out


def _deserialize_aws_json_1_1(data: dict) -> CostFilters:
    out: CostFilters = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_budgets.types.dimension_values

        out[key] = capo_budgets.types.dimension_values._deserialize_aws_json_1_1(value)
    return out

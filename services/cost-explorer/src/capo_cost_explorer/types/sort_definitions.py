"""Generated from Smithy shape ``com.amazonaws.costexplorer#SortDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.sort_definition

SortDefinitions: TypeAlias = list[
    "capo_cost_explorer.types.sort_definition.SortDefinition"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortDefinitions) -> list:
    import capo_cost_explorer.types.sort_definition

    out: list = []
    for item in value:
        out.append(
            capo_cost_explorer.types.sort_definition._serialize_aws_json_1_1(item)
        )
    return out

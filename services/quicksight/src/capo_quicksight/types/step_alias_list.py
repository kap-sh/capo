"""Generated from Smithy shape ``com.amazonaws.quicksight#StepAliasList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.step_alias_mapping

StepAliasList: TypeAlias = list[
    "capo_quicksight.types.step_alias_mapping.StepAliasMapping"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StepAliasList:
    import capo_quicksight.types.step_alias_mapping

    out: StepAliasList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.step_alias_mapping._deserialize_json(item))
    return out

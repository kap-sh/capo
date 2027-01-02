"""Generated from Smithy shape ``com.amazonaws.quicksight#PivotTableConditionalFormattingScopeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.pivot_table_conditional_formatting_scope

PivotTableConditionalFormattingScopeList: TypeAlias = list[
    "capo_quicksight.types.pivot_table_conditional_formatting_scope.PivotTableConditionalFormattingScope"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PivotTableConditionalFormattingScopeList) -> list:
    import capo_quicksight.types.pivot_table_conditional_formatting_scope

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.pivot_table_conditional_formatting_scope._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> PivotTableConditionalFormattingScopeList:
    import capo_quicksight.types.pivot_table_conditional_formatting_scope

    out: PivotTableConditionalFormattingScopeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.pivot_table_conditional_formatting_scope._deserialize_json(
                item
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.quicksight#PivotTableFieldCollapseStateOptionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.pivot_table_field_collapse_state_option

PivotTableFieldCollapseStateOptionList: TypeAlias = list[
    "capo_quicksight.types.pivot_table_field_collapse_state_option.PivotTableFieldCollapseStateOption"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PivotTableFieldCollapseStateOptionList) -> list:
    import capo_quicksight.types.pivot_table_field_collapse_state_option

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.pivot_table_field_collapse_state_option._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> PivotTableFieldCollapseStateOptionList:
    import capo_quicksight.types.pivot_table_field_collapse_state_option

    out: PivotTableFieldCollapseStateOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.pivot_table_field_collapse_state_option._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: PivotTableFieldCollapseStateOptionList) -> list[Any]:
    import capo_quicksight.types.pivot_table_field_collapse_state_option

    return [
        capo_quicksight.types.pivot_table_field_collapse_state_option._redact_sensitive(
            item
        )
        for item in value
    ]

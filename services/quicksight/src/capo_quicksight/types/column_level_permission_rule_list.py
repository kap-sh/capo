"""Generated from Smithy shape ``com.amazonaws.quicksight#ColumnLevelPermissionRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.column_level_permission_rule

ColumnLevelPermissionRuleList: TypeAlias = list[
    "capo_quicksight.types.column_level_permission_rule.ColumnLevelPermissionRule"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnLevelPermissionRuleList) -> list:
    import capo_quicksight.types.column_level_permission_rule

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.column_level_permission_rule._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> ColumnLevelPermissionRuleList:
    import capo_quicksight.types.column_level_permission_rule

    out: ColumnLevelPermissionRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.column_level_permission_rule._deserialize_json(item)
        )
    return out

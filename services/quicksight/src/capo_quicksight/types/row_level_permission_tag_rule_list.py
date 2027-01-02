"""Generated from Smithy shape ``com.amazonaws.quicksight#RowLevelPermissionTagRuleList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.row_level_permission_tag_rule

RowLevelPermissionTagRuleList: TypeAlias = list[
    "capo_quicksight.types.row_level_permission_tag_rule.RowLevelPermissionTagRule"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RowLevelPermissionTagRuleList) -> list:
    import capo_quicksight.types.row_level_permission_tag_rule

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.row_level_permission_tag_rule._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> RowLevelPermissionTagRuleList:
    import capo_quicksight.types.row_level_permission_tag_rule

    out: RowLevelPermissionTagRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.row_level_permission_tag_rule._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RowLevelPermissionTagRuleList) -> list[Any]:
    import capo_quicksight.types.row_level_permission_tag_rule

    return [
        capo_quicksight.types.row_level_permission_tag_rule._redact_sensitive(item)
        for item in value
    ]

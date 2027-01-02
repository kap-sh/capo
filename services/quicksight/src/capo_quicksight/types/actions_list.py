"""Generated from Smithy shape ``com.amazonaws.quicksight#ActionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.actions_list_member_string

ActionsList: TypeAlias = list[
    "capo_quicksight.types.actions_list_member_string.ActionsListMemberString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ActionsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ActionsList:
    return [item for item in data if item is not None]

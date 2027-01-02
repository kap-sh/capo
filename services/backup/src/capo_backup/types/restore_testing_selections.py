"""Generated from Smithy shape ``com.amazonaws.backup#RestoreTestingSelections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.restore_testing_selection_for_list

RestoreTestingSelections: TypeAlias = list[
    "capo_backup.types.restore_testing_selection_for_list.RestoreTestingSelectionForList"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RestoreTestingSelections:
    import capo_backup.types.restore_testing_selection_for_list

    out: RestoreTestingSelections = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup.types.restore_testing_selection_for_list._deserialize_json(item)
        )
    return out

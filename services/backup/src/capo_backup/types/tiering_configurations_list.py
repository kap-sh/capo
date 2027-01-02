"""Generated from Smithy shape ``com.amazonaws.backup#TieringConfigurationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.tiering_configurations_list_member

TieringConfigurationsList: TypeAlias = list[
    "capo_backup.types.tiering_configurations_list_member.TieringConfigurationsListMember"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TieringConfigurationsList:
    import capo_backup.types.tiering_configurations_list_member

    out: TieringConfigurationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_backup.types.tiering_configurations_list_member._deserialize_json(item)
        )
    return out

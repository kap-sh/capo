"""Generated from Smithy shape ``com.amazonaws.mwaa#TeamNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mwaa.types.team_name_string

TeamNameList: TypeAlias = list["capo_mwaa.types.team_name_string.TeamNameString"]


# --- restJson1 ser/de ---
def _serialize_json(value: TeamNameList) -> list:
    return list(value)

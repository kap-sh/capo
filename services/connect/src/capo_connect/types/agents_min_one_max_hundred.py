"""Generated from Smithy shape ``com.amazonaws.connect#AgentsMinOneMaxHundred``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.user_id

AgentsMinOneMaxHundred: TypeAlias = list["capo_connect.types.user_id.UserId"]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentsMinOneMaxHundred) -> list:
    return list(value)

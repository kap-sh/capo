"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#UserIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.user_id

UserIds: TypeAlias = list["capo_codeguru_reviewer.types.user_id.UserId"]


# --- restJson1 ser/de ---
def _serialize_json(value: UserIds) -> list:
    return list(value)

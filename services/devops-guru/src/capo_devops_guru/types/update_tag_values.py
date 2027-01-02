"""Generated from Smithy shape ``com.amazonaws.devopsguru#UpdateTagValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.tag_value

UpdateTagValues: TypeAlias = list["capo_devops_guru.types.tag_value.TagValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateTagValues) -> list:
    return list(value)

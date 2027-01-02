"""Generated from Smithy shape ``com.amazonaws.inspector2#CloudSecurityGroupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.non_empty_string

CloudSecurityGroupIdList: TypeAlias = list[
    "capo_inspector2.types.non_empty_string.NonEmptyString"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CloudSecurityGroupIdList:
    return [item for item in data if item is not None]

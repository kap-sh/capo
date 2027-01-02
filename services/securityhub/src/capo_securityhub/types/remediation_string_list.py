"""Generated from Smithy shape ``com.amazonaws.securityhub#RemediationStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string

RemediationStringList: TypeAlias = list[
    "capo_securityhub.types.non_empty_string.NonEmptyString"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RemediationStringList:
    return [item for item in data if item is not None]

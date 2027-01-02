"""Generated from Smithy shape ``com.amazonaws.securityhub#EnabledSecurityControlIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string

EnabledSecurityControlIdentifierList: TypeAlias = list[
    "capo_securityhub.types.non_empty_string.NonEmptyString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnabledSecurityControlIdentifierList) -> list:
    return list(value)


def _deserialize_json(data: list) -> EnabledSecurityControlIdentifierList:
    return [item for item in data if item is not None]

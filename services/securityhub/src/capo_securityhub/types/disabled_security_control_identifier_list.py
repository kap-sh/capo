"""Generated from Smithy shape ``com.amazonaws.securityhub#DisabledSecurityControlIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string

DisabledSecurityControlIdentifierList: TypeAlias = list[
    "capo_securityhub.types.non_empty_string.NonEmptyString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DisabledSecurityControlIdentifierList) -> list:
    return list(value)


def _deserialize_json(data: list) -> DisabledSecurityControlIdentifierList:
    return [item for item in data if item is not None]

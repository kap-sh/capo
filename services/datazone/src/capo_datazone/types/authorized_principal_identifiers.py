"""Generated from Smithy shape ``com.amazonaws.datazone#AuthorizedPrincipalIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.authorized_principal_identifier

AuthorizedPrincipalIdentifiers: TypeAlias = list[
    "capo_datazone.types.authorized_principal_identifier.AuthorizedPrincipalIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AuthorizedPrincipalIdentifiers) -> list:
    return list(value)


def _deserialize_json(data: list) -> AuthorizedPrincipalIdentifiers:
    return [item for item in data if item is not None]

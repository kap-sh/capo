"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#AccountIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.account_identifier

AccountIdentifiers: TypeAlias = list[
    "capo_observabilityadmin.types.account_identifier.AccountIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AccountIdentifiers) -> list:
    return list(value)

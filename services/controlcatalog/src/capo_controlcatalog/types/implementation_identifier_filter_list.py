"""Generated from Smithy shape ``com.amazonaws.controlcatalog#ImplementationIdentifierFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.implementation_identifier

ImplementationIdentifierFilterList: TypeAlias = list[
    "capo_controlcatalog.types.implementation_identifier.ImplementationIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ImplementationIdentifierFilterList) -> list:
    return list(value)

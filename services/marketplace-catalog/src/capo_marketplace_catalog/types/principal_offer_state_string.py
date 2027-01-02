"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferStateString``."""

from typing import Literal, TypeAlias, cast

PrincipalOfferStateString: TypeAlias = Literal[
    "Draft",
    "Released",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalOfferStateString) -> str:
    return value


def _deserialize_json(data: str) -> PrincipalOfferStateString:
    return cast(PrincipalOfferStateString, data)

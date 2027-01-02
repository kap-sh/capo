"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#VerificationSource``."""

from typing import Literal, TypeAlias, cast

VerificationSource: TypeAlias = Literal[
    "AWS_VERIFIED",
    "SELF_ATTESTED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> VerificationSource:
    return cast(VerificationSource, data)

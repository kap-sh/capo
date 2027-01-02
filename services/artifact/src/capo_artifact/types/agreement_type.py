"""Generated from Smithy shape ``com.amazonaws.artifact#AgreementType``."""

from typing import Literal, TypeAlias, cast

AgreementType: TypeAlias = Literal[
    "CUSTOM",
    "DEFAULT",
    "MODIFIED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AgreementType:
    return cast(AgreementType, data)

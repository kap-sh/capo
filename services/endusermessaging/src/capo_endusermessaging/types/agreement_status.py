"""Generated from Smithy shape ``com.amazonaws.endusermessaging#AgreementStatus``."""

from typing import Literal, TypeAlias, cast

AgreementStatus: TypeAlias = Literal[
    "ACTIVE",
    "INACTIVE",
    "ARCHIVED",
]


# --- restJson1 ser/de ---
def serialize_json(value: AgreementStatus) -> str:
    return value


def deserialize_json(data: str) -> AgreementStatus:
    return cast(AgreementStatus, data)

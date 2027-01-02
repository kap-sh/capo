"""Generated from Smithy shape ``com.amazonaws.taxsettings#UaeTaxRegistrationNumberType``."""

from typing import Literal, TypeAlias, cast

UaeTaxRegistrationNumberType: TypeAlias = Literal[
    "VATTaxRegistrationNumber",
    "LocalTaxRegistrationNumber",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UaeTaxRegistrationNumberType) -> str:
    return value


def _deserialize_json(data: str) -> UaeTaxRegistrationNumberType:
    return cast(UaeTaxRegistrationNumberType, data)

"""Generated from Smithy shape ``com.amazonaws.taxsettings#NorwayTaxRegistrationNumberType``."""

from typing import Literal, TypeAlias, cast

"""<p>The tax registration number type in Norway.</p>"""
NorwayTaxRegistrationNumberType: TypeAlias = Literal[
    "TaxRegistrationNumber",
    "LocalRegistrationNumber",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NorwayTaxRegistrationNumberType) -> str:
    return value


def _deserialize_json(data: str) -> NorwayTaxRegistrationNumberType:
    return cast(NorwayTaxRegistrationNumberType, data)

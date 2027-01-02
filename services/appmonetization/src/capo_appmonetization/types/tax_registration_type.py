"""Generated from Smithy shape ``com.amazonaws.appmonetization#TaxRegistrationType``."""

from typing import Literal, TypeAlias, cast

"""The tax a registration is for, or the entity identifier it carries. New values may be added."""
TaxRegistrationType: TypeAlias = Literal[
    "SALES_USE",
    "RETAIL_DELIVERY_FEE",
    "VAT",
    "VAT_OSS",
    "VAT_IOSS",
    "GST",
    "FEDERAL_EIN",
    "CPF",
    "CNPJ",
    "SST",
    "TIN",
    "NIP",
    "NPWP",
    "NCID",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TaxRegistrationType) -> str:
    return value


def _deserialize_json(data: str) -> TaxRegistrationType:
    return cast(TaxRegistrationType, data)

"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SellerComplianceDocumentType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a seller compliance document. This field has one of the following values:</p> <dl> <dt>IN_FORM_41</dt> <dd> <p>A Form 41 tax filing.</p> </dd> <dt>IN_NO_PERMANENT_ESTABLISHMENT_DECLARATION</dt> <dd> <p>A No Permanent Establishment declaration.</p> </dd> <dt>IN_TAX_RESIDENCY_CERTIFICATE</dt> <dd> <p>A tax residency certificate.</p> </dd> </dl>"""
SellerComplianceDocumentType: TypeAlias = Literal[
    "IN_NO_PERMANENT_ESTABLISHMENT_DECLARATION",
    "IN_TAX_RESIDENCY_CERTIFICATE",
    "IN_FORM_41",
]


# --- restJson1 ser/de ---
def serialize_json(value: SellerComplianceDocumentType) -> str:
    return value


def deserialize_json(data: str) -> SellerComplianceDocumentType:
    return cast(SellerComplianceDocumentType, data)

"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingAttributeType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a listing attribute. This field has one of the following values:</p> <dl> <dt>CASE_STUDY</dt> <dd> <p>Case studies associated with the listing.</p> </dd> <dt>SPECIALIZATION_DETAIL</dt> <dd> <p>Specializations earned for the listing.</p> </dd> <dt>TRUST_CENTER_CERTIFICATION</dt> <dd> <p>Trust center certifications associated with the listing.</p> </dd> <dt>TRUST_CENTER_CONTROL</dt> <dd> <p>Trust center controls associated with the listing.</p> </dd> <dt>TRUST_CENTER_DOCUMENT</dt> <dd> <p>Trust center documents associated with the listing.</p> </dd> <dt>TRUST_CENTER_FAQ</dt> <dd> <p>The trust center FAQ associated with the listing.</p> </dd> <dt>TRUST_CENTER_SOURCE</dt> <dd> <p>Trust center sources associated with the listing.</p> </dd> <dt>TRUST_CENTER_UPDATE</dt> <dd> <p>Trust center updates associated with the listing.</p> </dd> </dl>"""
ListingAttributeType: TypeAlias = Literal[
    "CASE_STUDY",
    "SPECIALIZATION_DETAIL",
    "TRUST_CENTER_SOURCE",
    "TRUST_CENTER_CERTIFICATION",
    "TRUST_CENTER_DOCUMENT",
    "TRUST_CENTER_CONTROL",
    "TRUST_CENTER_FAQ",
    "TRUST_CENTER_UPDATE",
]


# --- restJson1 ser/de ---
def serialize_json(value: ListingAttributeType) -> str:
    return value


def deserialize_json(data: str) -> ListingAttributeType:
    return cast(ListingAttributeType, data)

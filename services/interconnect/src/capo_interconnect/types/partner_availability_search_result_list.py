"""Generated from Smithy shape ``com.amazonaws.interconnect#PartnerAvailabilitySearchResultList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_interconnect.types.partner_availability_search_result

PartnerAvailabilitySearchResultList: TypeAlias = list[
    "capo_interconnect.types.partner_availability_search_result.PartnerAvailabilitySearchResult"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PartnerAvailabilitySearchResultList) -> list:
    import capo_interconnect.types.partner_availability_search_result

    out: list = []
    for item in value:
        out.append(
            capo_interconnect.types.partner_availability_search_result.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> PartnerAvailabilitySearchResultList:
    import capo_interconnect.types.partner_availability_search_result

    out: PartnerAvailabilitySearchResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_interconnect.types.partner_availability_search_result.deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PartnerAvailabilitySearchResultList) -> list:
    import capo_interconnect.types.partner_availability_search_result

    out: list = []
    for item in value:
        out.append(
            capo_interconnect.types.partner_availability_search_result.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> PartnerAvailabilitySearchResultList:
    import capo_interconnect.types.partner_availability_search_result

    out: PartnerAvailabilitySearchResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_interconnect.types.partner_availability_search_result.deserialize_cbor(
                item
            )
        )
    return out


def redact_sensitive(value: PartnerAvailabilitySearchResultList) -> list[Any]:
    import capo_interconnect.types.partner_availability_search_result

    return [
        capo_interconnect.types.partner_availability_search_result.redact_sensitive(
            item
        )
        for item in value
    ]

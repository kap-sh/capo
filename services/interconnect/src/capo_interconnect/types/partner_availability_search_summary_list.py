"""Generated from Smithy shape ``com.amazonaws.interconnect#PartnerAvailabilitySearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_interconnect.types.partner_availability_search_summary

PartnerAvailabilitySearchSummaryList: TypeAlias = list[
    "capo_interconnect.types.partner_availability_search_summary.PartnerAvailabilitySearchSummary"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PartnerAvailabilitySearchSummaryList) -> list:
    import capo_interconnect.types.partner_availability_search_summary

    out: list = []
    for item in value:
        out.append(
            capo_interconnect.types.partner_availability_search_summary.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> PartnerAvailabilitySearchSummaryList:
    import capo_interconnect.types.partner_availability_search_summary

    out: PartnerAvailabilitySearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_interconnect.types.partner_availability_search_summary.deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PartnerAvailabilitySearchSummaryList) -> list:
    import capo_interconnect.types.partner_availability_search_summary

    out: list = []
    for item in value:
        out.append(
            capo_interconnect.types.partner_availability_search_summary.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> PartnerAvailabilitySearchSummaryList:
    import capo_interconnect.types.partner_availability_search_summary

    out: PartnerAvailabilitySearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_interconnect.types.partner_availability_search_summary.deserialize_cbor(
                item
            )
        )
    return out

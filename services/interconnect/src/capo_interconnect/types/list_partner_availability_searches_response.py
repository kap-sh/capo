"""Generated from Smithy shape ``com.amazonaws.interconnect#ListPartnerAvailabilitySearchesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_interconnect.types.next_token
    import capo_interconnect.types.partner_availability_search_summary_list


class ListPartnerAvailabilitySearchesResponse(TypedDict, closed=True):
    items: "capo_interconnect.types.partner_availability_search_summary_list.PartnerAvailabilitySearchSummaryList"
    """<p>The list of <a>PartnerAvailabilitySearchSummary</a> objects.</p>"""
    next_token: NotRequired["capo_interconnect.types.next_token.NextToken"]
    """<p>A pagination token for use in subsequent calls to fetch the next page of results.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListPartnerAvailabilitySearchesResponse) -> dict:
    out: dict = {}
    import capo_interconnect.types.partner_availability_search_summary_list

    out["items"] = (
        capo_interconnect.types.partner_availability_search_summary_list.serialize_aws_json_1_0(
            value["items"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListPartnerAvailabilitySearchesResponse:
    out: ListPartnerAvailabilitySearchesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_interconnect.types.partner_availability_search_summary_list

        out["items"] = (
            capo_interconnect.types.partner_availability_search_summary_list.deserialize_aws_json_1_0(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListPartnerAvailabilitySearchesResponse) -> dict:
    out: dict = {}
    import capo_interconnect.types.partner_availability_search_summary_list

    out["items"] = (
        capo_interconnect.types.partner_availability_search_summary_list.serialize_cbor(
            value["items"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListPartnerAvailabilitySearchesResponse:
    out: ListPartnerAvailabilitySearchesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_interconnect.types.partner_availability_search_summary_list

        out["items"] = (
            capo_interconnect.types.partner_availability_search_summary_list.deserialize_cbor(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

"""Generated from Smithy shape ``com.amazonaws.interconnect#GetPartnerAvailabilitySearchRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_interconnect.types.search_identifier


class GetPartnerAvailabilitySearchRequest(TypedDict, closed=True):
    search_identifier: "capo_interconnect.types.search_identifier.SearchIdentifier"
    """<p>The identifier of the search, as returned by <a>StartPartnerAvailabilitySearch</a>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetPartnerAvailabilitySearchRequest) -> dict:
    out: dict = {}
    out["searchIdentifier"] = value["search_identifier"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetPartnerAvailabilitySearchRequest:
    out: GetPartnerAvailabilitySearchRequest = {}  # type: ignore[typeddict-item]
    if data.get("searchIdentifier") is not None:
        out["search_identifier"] = data["searchIdentifier"]
    else:
        out["search_identifier"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetPartnerAvailabilitySearchRequest) -> dict:
    out: dict = {}
    out["searchIdentifier"] = value["search_identifier"]
    return out


def deserialize_cbor(data: dict) -> GetPartnerAvailabilitySearchRequest:
    out: GetPartnerAvailabilitySearchRequest = {}  # type: ignore[typeddict-item]
    if data.get("searchIdentifier") is not None:
        out["search_identifier"] = data["searchIdentifier"]
    else:
        out["search_identifier"] = ""
    return out

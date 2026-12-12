"""Generated from Smithy shape ``com.amazonaws.interconnect#GetPartnerAvailabilitySearchResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_interconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_interconnect.types.partner_availability_search_metadata
    import capo_interconnect.types.partner_availability_search_result_list


class GetPartnerAvailabilitySearchResponse(TypedDict, closed=True):
    metadata: "capo_interconnect.types.partner_availability_search_metadata.PartnerAvailabilitySearchMetadata"
    """<p>The <a>PartnerAvailabilitySearchMetadata</a> of the search, including its status.</p>"""
    results: "capo_interconnect.types.partner_availability_search_result_list.PartnerAvailabilitySearchResultList"
    """<p>The <a>PartnerAvailabilitySearchResult</a> objects received so far, one for each partner that has responded.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetPartnerAvailabilitySearchResponse) -> dict:
    out: dict = {}
    import capo_interconnect.types.partner_availability_search_metadata

    out["metadata"] = (
        capo_interconnect.types.partner_availability_search_metadata.serialize_aws_json_1_0(
            value["metadata"]
        )
    )
    import capo_interconnect.types.partner_availability_search_result_list

    out["results"] = (
        capo_interconnect.types.partner_availability_search_result_list.serialize_aws_json_1_0(
            value["results"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetPartnerAvailabilitySearchResponse:
    out: GetPartnerAvailabilitySearchResponse = {}  # type: ignore[typeddict-item]
    if data.get("metadata") is not None:
        import capo_interconnect.types.partner_availability_search_metadata

        out["metadata"] = (
            capo_interconnect.types.partner_availability_search_metadata.deserialize_aws_json_1_0(
                data["metadata"]
            )
        )
    else:
        raise DeserializationError(
            "GetPartnerAvailabilitySearchResponse.metadata required"
        )
    if data.get("results") is not None:
        import capo_interconnect.types.partner_availability_search_result_list

        out["results"] = (
            capo_interconnect.types.partner_availability_search_result_list.deserialize_aws_json_1_0(
                data["results"]
            )
        )
    else:
        out["results"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetPartnerAvailabilitySearchResponse) -> dict:
    out: dict = {}
    import capo_interconnect.types.partner_availability_search_metadata

    out["metadata"] = (
        capo_interconnect.types.partner_availability_search_metadata.serialize_cbor(
            value["metadata"]
        )
    )
    import capo_interconnect.types.partner_availability_search_result_list

    out["results"] = (
        capo_interconnect.types.partner_availability_search_result_list.serialize_cbor(
            value["results"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> GetPartnerAvailabilitySearchResponse:
    out: GetPartnerAvailabilitySearchResponse = {}  # type: ignore[typeddict-item]
    if data.get("metadata") is not None:
        import capo_interconnect.types.partner_availability_search_metadata

        out["metadata"] = (
            capo_interconnect.types.partner_availability_search_metadata.deserialize_cbor(
                data["metadata"]
            )
        )
    else:
        raise DeserializationError(
            "GetPartnerAvailabilitySearchResponse.metadata required"
        )
    if data.get("results") is not None:
        import capo_interconnect.types.partner_availability_search_result_list

        out["results"] = (
            capo_interconnect.types.partner_availability_search_result_list.deserialize_cbor(
                data["results"]
            )
        )
    else:
        out["results"] = []
    return out


def redact_sensitive(value: GetPartnerAvailabilitySearchResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "metadata" in value:
        import capo_interconnect.types.partner_availability_search_metadata

        out["metadata"] = (
            capo_interconnect.types.partner_availability_search_metadata.redact_sensitive(
                value["metadata"]
            )
        )
    if "results" in value:
        import capo_interconnect.types.partner_availability_search_result_list

        out["results"] = (
            capo_interconnect.types.partner_availability_search_result_list.redact_sensitive(
                value["results"]
            )
        )
    return out

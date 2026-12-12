"""Generated from Smithy shape ``com.amazonaws.interconnect#StartPartnerAvailabilitySearchResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_interconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_interconnect.types.address
    import capo_interconnect.types.search_identifier


class StartPartnerAvailabilitySearchResponse(TypedDict, closed=True):
    id: "capo_interconnect.types.search_identifier.SearchIdentifier"
    """<p>The identifier of the search.</p>"""
    canonical_address: "capo_interconnect.types.address.Address"
    """<p>The standardized form of the requested <a>Address</a> that the search uses.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: StartPartnerAvailabilitySearchResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_interconnect.types.address

    out["canonicalAddress"] = capo_interconnect.types.address.serialize_aws_json_1_0(
        value["canonical_address"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> StartPartnerAvailabilitySearchResponse:
    out: StartPartnerAvailabilitySearchResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("canonicalAddress") is not None:
        import capo_interconnect.types.address

        out["canonical_address"] = (
            capo_interconnect.types.address.deserialize_aws_json_1_0(
                data["canonicalAddress"]
            )
        )
    else:
        raise DeserializationError(
            "StartPartnerAvailabilitySearchResponse.canonical_address required"
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StartPartnerAvailabilitySearchResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_interconnect.types.address

    out["canonicalAddress"] = capo_interconnect.types.address.serialize_cbor(
        value["canonical_address"]
    )
    return out


def deserialize_cbor(data: dict) -> StartPartnerAvailabilitySearchResponse:
    out: StartPartnerAvailabilitySearchResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("canonicalAddress") is not None:
        import capo_interconnect.types.address

        out["canonical_address"] = capo_interconnect.types.address.deserialize_cbor(
            data["canonicalAddress"]
        )
    else:
        raise DeserializationError(
            "StartPartnerAvailabilitySearchResponse.canonical_address required"
        )
    return out


def redact_sensitive(value: StartPartnerAvailabilitySearchResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "canonical_address" in value:
        out["canonical_address"] = "*** Sensitive Data Redacted ***"
    return out

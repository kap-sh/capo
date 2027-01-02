"""Generated from Smithy shape ``com.amazonaws.interconnect#StartPartnerAvailabilitySearchRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_interconnect.types.address
    import capo_interconnect.types.connection_bandwidth


class StartPartnerAvailabilitySearchRequest(TypedDict, closed=True):
    address: "capo_interconnect.types.address.Address"
    """<p>The <a>Address</a> to search for partner connectivity.</p>"""
    bandwidth: NotRequired[
        "capo_interconnect.types.connection_bandwidth.ConnectionBandwidth"
    ]
    """<p>Limit results to partners that offer this bandwidth, for example <code>1Gbps</code>.</p>"""
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service returns the result of the original request and does not start a new search.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StartPartnerAvailabilitySearchRequest) -> dict:
    out: dict = {}
    import capo_interconnect.types.address

    out["address"] = capo_interconnect.types.address._serialize_aws_json_1_0(
        value["address"]
    )
    if "bandwidth" in value:
        out["bandwidth"] = value["bandwidth"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartPartnerAvailabilitySearchRequest) -> dict:
    out: dict = {}
    import capo_interconnect.types.address

    out["address"] = capo_interconnect.types.address._serialize_cbor(value["address"])
    if "bandwidth" in value:
        out["bandwidth"] = value["bandwidth"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def _redact_sensitive(value: StartPartnerAvailabilitySearchRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "address" in value:
        out["address"] = "*** Sensitive Data Redacted ***"
    return out

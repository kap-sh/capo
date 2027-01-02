"""Generated from Smithy shape ``com.amazonaws.wafv2#EventActorChange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.asn_organization_string
    import capo_wafv2.types.asn_string
    import capo_wafv2.types.country_string
    import capo_wafv2.types.ip_address_string
    import capo_wafv2.types.timestamp
    import capo_wafv2.types.tls_fingerprint_string


class EventActorChange(TypedDict, closed=True):
    change_time: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The time of the change.</p>"""
    client_ip: NotRequired["capo_wafv2.types.ip_address_string.IpAddressString"]
    """<p>The client IP address of the event actor after the change.</p>"""
    tls_fingerprint: NotRequired[
        "capo_wafv2.types.tls_fingerprint_string.TlsFingerprintString"
    ]
    """<p>The TLS fingerprint of the event actor after the change, such as a JA3 or JA4 fingerprint.</p>"""
    asn: NotRequired["capo_wafv2.types.asn_string.AsnString"]
    """<p>The autonomous system number (ASN) that is associated with the client IP address after the change.</p>"""
    asn_organization: NotRequired[
        "capo_wafv2.types.asn_organization_string.AsnOrganizationString"
    ]
    """<p>The name of the organization that owns the ASN after the change.</p>"""
    country: NotRequired["capo_wafv2.types.country_string.CountryString"]
    """<p>The country of the client IP address after the change.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventActorChange:
    out: EventActorChange = {}  # type: ignore[typeddict-item]
    if data.get("ChangeTime") is not None:
        import capo_wafv2.types.timestamp

        out["change_time"] = capo_wafv2.types.timestamp._deserialize_aws_json_1_1(
            data["ChangeTime"]
        )
    if data.get("ClientIp") is not None:
        out["client_ip"] = data["ClientIp"]
    if data.get("TlsFingerprint") is not None:
        out["tls_fingerprint"] = data["TlsFingerprint"]
    if data.get("Asn") is not None:
        out["asn"] = data["Asn"]
    if data.get("AsnOrganization") is not None:
        out["asn_organization"] = data["AsnOrganization"]
    if data.get("Country") is not None:
        out["country"] = data["Country"]
    return out

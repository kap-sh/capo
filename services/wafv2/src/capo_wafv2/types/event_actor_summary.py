"""Generated from Smithy shape ``com.amazonaws.wafv2#EventActorSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.asn_organization_string
    import capo_wafv2.types.asn_string
    import capo_wafv2.types.auth_fingerprint_string
    import capo_wafv2.types.counted_value
    import capo_wafv2.types.country_string
    import capo_wafv2.types.entity_id
    import capo_wafv2.types.ip_address_string
    import capo_wafv2.types.timestamp
    import capo_wafv2.types.tls_fingerprint_string


class EventActorSummary(TypedDict, closed=True):
    event_actor_id: "capo_wafv2.types.entity_id.EntityId"
    """<p>The unique identifier of the event actor. You provide this to <a>GetEventActor</a> to retrieve the details of the event actor.</p>"""
    client_ip: NotRequired["capo_wafv2.types.ip_address_string.IpAddressString"]
    """<p>The client IP address of the event actor.</p>"""
    tls_fingerprint: NotRequired[
        "capo_wafv2.types.tls_fingerprint_string.TlsFingerprintString"
    ]
    """<p>The TLS fingerprint of the event actor, such as a JA3 or JA4 fingerprint.</p>"""
    asn: NotRequired["capo_wafv2.types.asn_string.AsnString"]
    """<p>The autonomous system number (ASN) that is associated with the client IP address of the event actor.</p>"""
    asn_organization: NotRequired[
        "capo_wafv2.types.asn_organization_string.AsnOrganizationString"
    ]
    """<p>The name of the organization that owns the ASN. For example, <code>AMAZON-02</code>.</p>"""
    country: NotRequired["capo_wafv2.types.country_string.CountryString"]
    """<p>The country of the client IP address of the event actor.</p>"""
    auth_fingerprint: NotRequired[
        "capo_wafv2.types.auth_fingerprint_string.AuthFingerprintString"
    ]
    """<p>A hash of the authentication credentials that the client of the event actor provides in the request. These can include a JSON Web Token (JWT), a JSON Web Encryption (JWE) token, an Amazon Web Services Signature Version 4 (SigV4) signature, or basic authentication credentials. You can use the fingerprint to match the same client across events and in your WAF logs.</p>"""
    created_at: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The time when WAF first observed the event actor.</p>"""
    event_count: "capo_wafv2.types.counted_value.CountedValue"
    """<p>The number of API security events that the event actor is associated with in the requested time window.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventActorSummary) -> dict:
    out: dict = {}
    out["EventActorId"] = value["event_actor_id"]
    if "client_ip" in value:
        out["ClientIp"] = value["client_ip"]
    if "tls_fingerprint" in value:
        out["TlsFingerprint"] = value["tls_fingerprint"]
    if "asn" in value:
        out["Asn"] = value["asn"]
    if "asn_organization" in value:
        out["AsnOrganization"] = value["asn_organization"]
    if "country" in value:
        out["Country"] = value["country"]
    if "auth_fingerprint" in value:
        out["AuthFingerprint"] = value["auth_fingerprint"]
    if "created_at" in value:
        import capo_wafv2.types.timestamp

        out["CreatedAt"] = capo_wafv2.types.timestamp.serialize_aws_json_1_1(
            value["created_at"]
        )
    out["EventCount"] = value.get("event_count", 0)
    return out


def deserialize_aws_json_1_1(data: dict) -> EventActorSummary:
    out: EventActorSummary = {}  # type: ignore[typeddict-item]
    if data.get("EventActorId") is not None:
        out["event_actor_id"] = data["EventActorId"]
    else:
        out["event_actor_id"] = ""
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
    if data.get("AuthFingerprint") is not None:
        out["auth_fingerprint"] = data["AuthFingerprint"]
    if data.get("CreatedAt") is not None:
        import capo_wafv2.types.timestamp

        out["created_at"] = capo_wafv2.types.timestamp.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("EventCount") is not None:
        out["event_count"] = data["EventCount"]
    else:
        out["event_count"] = 0
    return out

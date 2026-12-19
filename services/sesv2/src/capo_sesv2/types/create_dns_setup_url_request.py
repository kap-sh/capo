"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateDnsSetupUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.dns_setup_bimi
    import capo_sesv2.types.dns_setup_dkim
    import capo_sesv2.types.dns_setup_dmarc
    import capo_sesv2.types.dns_setup_mail_from
    import capo_sesv2.types.dns_setup_tracking
    import capo_sesv2.types.identity


class CreateDnsSetupUrlRequest(TypedDict, closed=True):
    email_identity: "capo_sesv2.types.identity.Identity"
    """<p>The domain identity that the DNS records apply to. This must be a domain identity in your account.</p>"""
    dkim: NotRequired["capo_sesv2.types.dns_setup_dkim.DnsSetupDkim"]
    """<p>Include this block to request the Easy DKIM CNAME records for the identity.</p>"""
    mail_from: NotRequired["capo_sesv2.types.dns_setup_mail_from.DnsSetupMailFrom"]
    """<p>Include this block to request the MX and Sender Policy Framework (SPF) records for the identity's custom MAIL FROM domain.</p>"""
    dmarc: NotRequired["capo_sesv2.types.dns_setup_dmarc.DnsSetupDmarc"]
    """<p>Include this block to request a Domain-based Message Authentication, Reporting, and Conformance (DMARC) record for the identity. Amazon SES leaves this record out when a DMARC record already exists at the identity, or at a parent domain whose DMARC policy a receiver would apply.</p>"""
    tracking: NotRequired["capo_sesv2.types.dns_setup_tracking.DnsSetupTracking"]
    """<p>Include this block to request the open and click tracking CNAME record for the identity, at the subdomain that you specify.</p>"""
    bimi: NotRequired["capo_sesv2.types.dns_setup_bimi.DnsSetupBimi"]
    """<p>Include this block to request a Brand Indicators for Message Identification (BIMI) record for the identity, at <code>default._bimi</code> below the domain identity. Amazon SES leaves this record out when a BIMI record already exists there, or is inherited from the identity's organizational domain.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateDnsSetupUrlRequest) -> dict:
    out: dict = {}
    if "dkim" in value:
        import capo_sesv2.types.dns_setup_dkim

        out["Dkim"] = capo_sesv2.types.dns_setup_dkim.serialize_json(value["dkim"])
    if "mail_from" in value:
        import capo_sesv2.types.dns_setup_mail_from

        out["MailFrom"] = capo_sesv2.types.dns_setup_mail_from.serialize_json(
            value["mail_from"]
        )
    if "dmarc" in value:
        import capo_sesv2.types.dns_setup_dmarc

        out["Dmarc"] = capo_sesv2.types.dns_setup_dmarc.serialize_json(value["dmarc"])
    if "tracking" in value:
        import capo_sesv2.types.dns_setup_tracking

        out["Tracking"] = capo_sesv2.types.dns_setup_tracking.serialize_json(
            value["tracking"]
        )
    if "bimi" in value:
        import capo_sesv2.types.dns_setup_bimi

        out["Bimi"] = capo_sesv2.types.dns_setup_bimi.serialize_json(value["bimi"])
    return out


def deserialize_json(data: dict) -> CreateDnsSetupUrlRequest:
    out: CreateDnsSetupUrlRequest = {}  # type: ignore[typeddict-item]
    if data.get("EmailIdentity") is not None:
        out["email_identity"] = data["EmailIdentity"]
    else:
        out["email_identity"] = ""
    if data.get("Dkim") is not None:
        import capo_sesv2.types.dns_setup_dkim

        out["dkim"] = capo_sesv2.types.dns_setup_dkim.deserialize_json(data["Dkim"])
    if data.get("MailFrom") is not None:
        import capo_sesv2.types.dns_setup_mail_from

        out["mail_from"] = capo_sesv2.types.dns_setup_mail_from.deserialize_json(
            data["MailFrom"]
        )
    if data.get("Dmarc") is not None:
        import capo_sesv2.types.dns_setup_dmarc

        out["dmarc"] = capo_sesv2.types.dns_setup_dmarc.deserialize_json(data["Dmarc"])
    if data.get("Tracking") is not None:
        import capo_sesv2.types.dns_setup_tracking

        out["tracking"] = capo_sesv2.types.dns_setup_tracking.deserialize_json(
            data["Tracking"]
        )
    if data.get("Bimi") is not None:
        import capo_sesv2.types.dns_setup_bimi

        out["bimi"] = capo_sesv2.types.dns_setup_bimi.deserialize_json(data["Bimi"])
    return out

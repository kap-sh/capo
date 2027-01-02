"""Generated from Smithy shape ``com.amazonaws.route53domains#UpdateDomainContactRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.consent
    import capo_route_53_domains.types.contact_detail
    import capo_route_53_domains.types.domain_name


class UpdateDomainContactRequest(TypedDict, closed=True):
    domain_name: "capo_route_53_domains.types.domain_name.DomainName"
    """<p>The name of the domain that you want to update contact information for.</p>"""
    admin_contact: NotRequired[
        "capo_route_53_domains.types.contact_detail.ContactDetail"
    ]
    """<p>Provides detailed contact information.</p>"""
    registrant_contact: NotRequired[
        "capo_route_53_domains.types.contact_detail.ContactDetail"
    ]
    """<p>Provides detailed contact information.</p>"""
    tech_contact: NotRequired[
        "capo_route_53_domains.types.contact_detail.ContactDetail"
    ]
    """<p>Provides detailed contact information.</p>"""
    consent: NotRequired["capo_route_53_domains.types.consent.Consent"]
    """<p> The maximum amount that you agree to pay for the owner change. Required if the domain is not free (consent price is more than USD $0.00).</p>"""
    billing_contact: NotRequired[
        "capo_route_53_domains.types.contact_detail.ContactDetail"
    ]
    """<p>Provides detailed contact information.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateDomainContactRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    if "admin_contact" in value:
        import capo_route_53_domains.types.contact_detail

        out["AdminContact"] = (
            capo_route_53_domains.types.contact_detail._serialize_aws_json_1_1(
                value["admin_contact"]
            )
        )
    if "registrant_contact" in value:
        import capo_route_53_domains.types.contact_detail

        out["RegistrantContact"] = (
            capo_route_53_domains.types.contact_detail._serialize_aws_json_1_1(
                value["registrant_contact"]
            )
        )
    if "tech_contact" in value:
        import capo_route_53_domains.types.contact_detail

        out["TechContact"] = (
            capo_route_53_domains.types.contact_detail._serialize_aws_json_1_1(
                value["tech_contact"]
            )
        )
    if "consent" in value:
        import capo_route_53_domains.types.consent

        out["Consent"] = capo_route_53_domains.types.consent._serialize_aws_json_1_1(
            value["consent"]
        )
    if "billing_contact" in value:
        import capo_route_53_domains.types.contact_detail

        out["BillingContact"] = (
            capo_route_53_domains.types.contact_detail._serialize_aws_json_1_1(
                value["billing_contact"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateDomainContactRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    if "admin_contact" in value:
        import capo_route_53_domains.types.contact_detail

        out["AdminContact"] = (
            capo_route_53_domains.types.contact_detail._serialize_cbor(
                value["admin_contact"]
            )
        )
    if "registrant_contact" in value:
        import capo_route_53_domains.types.contact_detail

        out["RegistrantContact"] = (
            capo_route_53_domains.types.contact_detail._serialize_cbor(
                value["registrant_contact"]
            )
        )
    if "tech_contact" in value:
        import capo_route_53_domains.types.contact_detail

        out["TechContact"] = capo_route_53_domains.types.contact_detail._serialize_cbor(
            value["tech_contact"]
        )
    if "consent" in value:
        import capo_route_53_domains.types.consent

        out["Consent"] = capo_route_53_domains.types.consent._serialize_cbor(
            value["consent"]
        )
    if "billing_contact" in value:
        import capo_route_53_domains.types.contact_detail

        out["BillingContact"] = (
            capo_route_53_domains.types.contact_detail._serialize_cbor(
                value["billing_contact"]
            )
        )
    return out


def _redact_sensitive(value: UpdateDomainContactRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "admin_contact" in value:
        out["admin_contact"] = "*** Sensitive Data Redacted ***"
    if "registrant_contact" in value:
        out["registrant_contact"] = "*** Sensitive Data Redacted ***"
    if "tech_contact" in value:
        out["tech_contact"] = "*** Sensitive Data Redacted ***"
    if "billing_contact" in value:
        out["billing_contact"] = "*** Sensitive Data Redacted ***"
    return out

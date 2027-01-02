"""Generated from Smithy shape ``com.amazonaws.route53domains#RenewDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.consent
    import capo_route_53_domains.types.current_expiry_year
    import capo_route_53_domains.types.domain_name
    import capo_route_53_domains.types.duration_in_years


class RenewDomainRequest(TypedDict, closed=True):
    domain_name: "capo_route_53_domains.types.domain_name.DomainName"
    """<p>The name of the domain that you want to renew.</p>"""
    duration_in_years: NotRequired[
        "capo_route_53_domains.types.duration_in_years.DurationInYears"
    ]
    """<p>The number of years that you want to renew the domain for. The maximum number of years depends on the top-level domain. For the range of valid values for your domain, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html">Domains that You Can Register with Amazon Route 53</a> in the <i>Amazon Route 53 Developer Guide</i>.</p> <p>Default: 1</p>"""
    current_expiry_year: (
        "capo_route_53_domains.types.current_expiry_year.CurrentExpiryYear"
    )
    """<p>The year when the registration for the domain is set to expire. This value must match the current expiration date for the domain.</p>"""
    consent: NotRequired["capo_route_53_domains.types.consent.Consent"]
    """<p>Specifies the maximum price that you agree to pay to renew the domain name. This element is required if the domain has registry premium pricing, and optional if the domain is priced at the standard rate for its TLD. If you include it and the renewal price is more than <code>MaxPrice</code>, the request fails.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RenewDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    if "duration_in_years" in value:
        out["DurationInYears"] = value["duration_in_years"]
    out["CurrentExpiryYear"] = value["current_expiry_year"]
    if "consent" in value:
        import capo_route_53_domains.types.consent

        out["Consent"] = capo_route_53_domains.types.consent._serialize_aws_json_1_1(
            value["consent"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RenewDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    if "duration_in_years" in value:
        out["DurationInYears"] = value["duration_in_years"]
    out["CurrentExpiryYear"] = value["current_expiry_year"]
    if "consent" in value:
        import capo_route_53_domains.types.consent

        out["Consent"] = capo_route_53_domains.types.consent._serialize_cbor(
            value["consent"]
        )
    return out

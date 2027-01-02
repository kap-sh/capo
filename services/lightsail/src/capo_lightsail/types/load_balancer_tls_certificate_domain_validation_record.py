"""Generated from Smithy shape ``com.amazonaws.lightsail#LoadBalancerTlsCertificateDomainValidationRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.domain_name
    import capo_lightsail.types.load_balancer_tls_certificate_dns_record_creation_state
    import capo_lightsail.types.load_balancer_tls_certificate_domain_status
    import capo_lightsail.types.non_empty_string


class LoadBalancerTlsCertificateDomainValidationRecord(TypedDict, closed=True):
    name: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>A fully qualified domain name in the certificate. For example, <code>example.com</code>.</p>"""
    type: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The type of validation record. For example, <code>CNAME</code> for domain validation.</p>"""
    value: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The value for that type.</p>"""
    validation_status: NotRequired[
        "capo_lightsail.types.load_balancer_tls_certificate_domain_status.LoadBalancerTlsCertificateDomainStatus"
    ]
    """<p>The validation status. Valid values are listed below.</p>"""
    domain_name: NotRequired["capo_lightsail.types.domain_name.DomainName"]
    """<p>The domain name against which your SSL/TLS certificate was validated.</p>"""
    dns_record_creation_state: NotRequired[
        "capo_lightsail.types.load_balancer_tls_certificate_dns_record_creation_state.LoadBalancerTlsCertificateDnsRecordCreationState"
    ]
    """<p>An object that describes the state of the canonical name (CNAME) records that are automatically added by Lightsail to the DNS of a domain to validate domain ownership.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> LoadBalancerTlsCertificateDomainValidationRecord:
    out: LoadBalancerTlsCertificateDomainValidationRecord = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("validationStatus") is not None:
        import capo_lightsail.types.load_balancer_tls_certificate_domain_status

        out["validation_status"] = (
            capo_lightsail.types.load_balancer_tls_certificate_domain_status._deserialize_aws_json_1_1(
                data["validationStatus"]
            )
        )
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("dnsRecordCreationState") is not None:
        import capo_lightsail.types.load_balancer_tls_certificate_dns_record_creation_state

        out["dns_record_creation_state"] = (
            capo_lightsail.types.load_balancer_tls_certificate_dns_record_creation_state._deserialize_aws_json_1_1(
                data["dnsRecordCreationState"]
            )
        )
    return out

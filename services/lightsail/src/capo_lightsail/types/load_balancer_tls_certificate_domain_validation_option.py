"""Generated from Smithy shape ``com.amazonaws.lightsail#LoadBalancerTlsCertificateDomainValidationOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.domain_name
    import capo_lightsail.types.load_balancer_tls_certificate_domain_status


class LoadBalancerTlsCertificateDomainValidationOption(TypedDict, closed=True):
    domain_name: NotRequired["capo_lightsail.types.domain_name.DomainName"]
    """<p>The fully qualified domain name in the certificate request.</p>"""
    validation_status: NotRequired[
        "capo_lightsail.types.load_balancer_tls_certificate_domain_status.LoadBalancerTlsCertificateDomainStatus"
    ]
    """<p>The status of the domain validation. Valid values are listed below.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> LoadBalancerTlsCertificateDomainValidationOption:
    out: LoadBalancerTlsCertificateDomainValidationOption = {}  # type: ignore[typeddict-item]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("validationStatus") is not None:
        import capo_lightsail.types.load_balancer_tls_certificate_domain_status

        out["validation_status"] = (
            capo_lightsail.types.load_balancer_tls_certificate_domain_status._deserialize_aws_json_1_1(
                data["validationStatus"]
            )
        )
    return out

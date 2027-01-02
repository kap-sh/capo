"""Generated from Smithy shape ``com.amazonaws.lightsail#LoadBalancerTlsCertificateDomainValidationOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.load_balancer_tls_certificate_domain_validation_option

LoadBalancerTlsCertificateDomainValidationOptionList: TypeAlias = list[
    "capo_lightsail.types.load_balancer_tls_certificate_domain_validation_option.LoadBalancerTlsCertificateDomainValidationOption"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> LoadBalancerTlsCertificateDomainValidationOptionList:
    import capo_lightsail.types.load_balancer_tls_certificate_domain_validation_option

    out: LoadBalancerTlsCertificateDomainValidationOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.load_balancer_tls_certificate_domain_validation_option._deserialize_aws_json_1_1(
                item
            )
        )
    return out

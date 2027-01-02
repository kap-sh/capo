"""Generated from Smithy shape ``com.amazonaws.lightsail#LoadBalancerTlsCertificateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.load_balancer_tls_certificate_summary

LoadBalancerTlsCertificateSummaryList: TypeAlias = list[
    "capo_lightsail.types.load_balancer_tls_certificate_summary.LoadBalancerTlsCertificateSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LoadBalancerTlsCertificateSummaryList:
    import capo_lightsail.types.load_balancer_tls_certificate_summary

    out: LoadBalancerTlsCertificateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.load_balancer_tls_certificate_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.lightsail#GetLoadBalancerTlsCertificatesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.load_balancer_tls_certificate_list


class GetLoadBalancerTlsCertificatesResult(TypedDict, closed=True):
    tls_certificates: NotRequired[
        "capo_lightsail.types.load_balancer_tls_certificate_list.LoadBalancerTlsCertificateList"
    ]
    """<p>An array of LoadBalancerTlsCertificate objects describing your SSL/TLS certificates.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLoadBalancerTlsCertificatesResult:
    out: GetLoadBalancerTlsCertificatesResult = {}  # type: ignore[typeddict-item]
    if data.get("tlsCertificates") is not None:
        import capo_lightsail.types.load_balancer_tls_certificate_list

        out["tls_certificates"] = (
            capo_lightsail.types.load_balancer_tls_certificate_list._deserialize_aws_json_1_1(
                data["tlsCertificates"]
            )
        )
    return out

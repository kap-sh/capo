"""Generated from Smithy shape ``com.amazonaws.lightsail#LoadBalancerTlsCertificateDnsRecordCreationState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.load_balancer_tls_certificate_dns_record_creation_state_code
    import capo_lightsail.types.string


class LoadBalancerTlsCertificateDnsRecordCreationState(TypedDict, closed=True):
    code: NotRequired[
        "capo_lightsail.types.load_balancer_tls_certificate_dns_record_creation_state_code.LoadBalancerTlsCertificateDnsRecordCreationStateCode"
    ]
    """<p>The status code for the automated DNS record creation.</p> <p>Following are the possible values:</p> <ul> <li> <p> <code>SUCCEEDED</code> - The validation records were successfully added.</p> </li> <li> <p> <code>STARTED</code> - The automatic DNS record creation has started.</p> </li> <li> <p> <code>FAILED</code> - The validation record addition failed.</p> </li> </ul>"""
    message: NotRequired["capo_lightsail.types.string.string"]
    """<p>The message that describes the reason for the status code.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> LoadBalancerTlsCertificateDnsRecordCreationState:
    out: LoadBalancerTlsCertificateDnsRecordCreationState = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_lightsail.types.load_balancer_tls_certificate_dns_record_creation_state_code

        out["code"] = (
            capo_lightsail.types.load_balancer_tls_certificate_dns_record_creation_state_code._deserialize_aws_json_1_1(
                data["code"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out

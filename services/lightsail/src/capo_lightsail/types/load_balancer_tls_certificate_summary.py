"""Generated from Smithy shape ``com.amazonaws.lightsail#LoadBalancerTlsCertificateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.boolean
    import capo_lightsail.types.resource_name


class LoadBalancerTlsCertificateSummary(TypedDict, closed=True):
    name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The name of the SSL/TLS certificate.</p>"""
    is_attached: NotRequired["capo_lightsail.types.boolean.boolean"]
    """<p>When <code>true</code>, the SSL/TLS certificate is attached to the Lightsail load balancer.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LoadBalancerTlsCertificateSummary:
    out: LoadBalancerTlsCertificateSummary = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("isAttached") is not None:
        out["is_attached"] = data["isAttached"]
    return out

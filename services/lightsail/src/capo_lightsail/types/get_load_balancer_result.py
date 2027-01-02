"""Generated from Smithy shape ``com.amazonaws.lightsail#GetLoadBalancerResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.load_balancer


class GetLoadBalancerResult(TypedDict, closed=True):
    load_balancer: NotRequired["capo_lightsail.types.load_balancer.LoadBalancer"]
    """<p>An object containing information about your load balancer.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLoadBalancerResult:
    out: GetLoadBalancerResult = {}  # type: ignore[typeddict-item]
    if data.get("loadBalancer") is not None:
        import capo_lightsail.types.load_balancer

        out["load_balancer"] = (
            capo_lightsail.types.load_balancer._deserialize_aws_json_1_1(
                data["loadBalancer"]
            )
        )
    return out

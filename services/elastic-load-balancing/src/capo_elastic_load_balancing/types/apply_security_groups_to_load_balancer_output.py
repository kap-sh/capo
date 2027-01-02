"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#ApplySecurityGroupsToLoadBalancerOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.security_groups


class ApplySecurityGroupsToLoadBalancerOutput(TypedDict, closed=True):
    security_groups: NotRequired[
        "capo_elastic_load_balancing.types.security_groups.SecurityGroups"
    ]
    """<p>The IDs of the security groups associated with the load balancer.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ApplySecurityGroupsToLoadBalancerOutput:
    out: ApplySecurityGroupsToLoadBalancerOutput = {}  # type: ignore[typeddict-item]
    child_security_groups = el.find("SecurityGroups")
    if child_security_groups is not None:
        import capo_elastic_load_balancing.types.security_groups

        out["security_groups"] = (
            capo_elastic_load_balancing.types.security_groups._deserialize_query(
                child_security_groups
            )
        )
    return out

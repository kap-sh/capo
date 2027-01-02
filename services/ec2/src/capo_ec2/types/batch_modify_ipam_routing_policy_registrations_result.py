"""Generated from Smithy shape ``com.amazonaws.ec2#BatchModifyIpamRoutingPolicyRegistrationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_routing_policy_registration_delta


class BatchModifyIpamRoutingPolicyRegistrationsResult(TypedDict, closed=True):
    ipam_routing_policy_registration_delta: NotRequired[
        "capo_ec2.types.ipam_routing_policy_registration_delta.IpamRoutingPolicyRegistrationDelta"
    ]
    """<p>Information about the routing policy registration delta created by this batch operation.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> BatchModifyIpamRoutingPolicyRegistrationsResult:
    out: BatchModifyIpamRoutingPolicyRegistrationsResult = {}  # type: ignore[typeddict-item]
    child_ipam_routing_policy_registration_delta = el.find(
        "ipamRoutingPolicyRegistrationDelta"
    )
    if child_ipam_routing_policy_registration_delta is not None:
        import capo_ec2.types.ipam_routing_policy_registration_delta

        out["ipam_routing_policy_registration_delta"] = (
            capo_ec2.types.ipam_routing_policy_registration_delta._deserialize_ec2_query(
                child_ipam_routing_policy_registration_delta
            )
        )
    return out

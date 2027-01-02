"""Generated from Smithy shape ``com.amazonaws.networkmanager#RoutingPolicyAssociationDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.routing_policy_association_detail

RoutingPolicyAssociationDetailsList: TypeAlias = list[
    "capo_networkmanager.types.routing_policy_association_detail.RoutingPolicyAssociationDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoutingPolicyAssociationDetailsList:
    import capo_networkmanager.types.routing_policy_association_detail

    out: RoutingPolicyAssociationDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.routing_policy_association_detail._deserialize_json(
                item
            )
        )
    return out

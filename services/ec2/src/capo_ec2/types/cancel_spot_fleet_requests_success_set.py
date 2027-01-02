"""Generated from Smithy shape ``com.amazonaws.ec2#CancelSpotFleetRequestsSuccessSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.cancel_spot_fleet_requests_success_item

CancelSpotFleetRequestsSuccessSet: TypeAlias = list[
    "capo_ec2.types.cancel_spot_fleet_requests_success_item.CancelSpotFleetRequestsSuccessItem"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CancelSpotFleetRequestsSuccessSet:
    import capo_ec2.types.cancel_spot_fleet_requests_success_item

    out: CancelSpotFleetRequestsSuccessSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.cancel_spot_fleet_requests_success_item._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> CancelSpotFleetRequestsSuccessSet:
    import capo_ec2.types.cancel_spot_fleet_requests_success_item

    out: CancelSpotFleetRequestsSuccessSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.cancel_spot_fleet_requests_success_item._deserialize_ec2_query(
                child
            )
        )
    return out

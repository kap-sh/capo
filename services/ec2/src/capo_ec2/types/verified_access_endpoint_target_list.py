"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessEndpointTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.verified_access_endpoint_target

VerifiedAccessEndpointTargetList: TypeAlias = list[
    "capo_ec2.types.verified_access_endpoint_target.VerifiedAccessEndpointTarget"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessEndpointTargetList:
    import capo_ec2.types.verified_access_endpoint_target

    out: VerifiedAccessEndpointTargetList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.verified_access_endpoint_target._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VerifiedAccessEndpointTargetList:
    import capo_ec2.types.verified_access_endpoint_target

    out: VerifiedAccessEndpointTargetList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.verified_access_endpoint_target._deserialize_ec2_query(child)
        )
    return out

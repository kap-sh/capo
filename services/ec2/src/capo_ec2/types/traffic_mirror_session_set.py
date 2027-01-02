"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficMirrorSessionSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.traffic_mirror_session

TrafficMirrorSessionSet: TypeAlias = list[
    "capo_ec2.types.traffic_mirror_session.TrafficMirrorSession"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TrafficMirrorSessionSet:
    import capo_ec2.types.traffic_mirror_session

    out: TrafficMirrorSessionSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.traffic_mirror_session._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> TrafficMirrorSessionSet:
    import capo_ec2.types.traffic_mirror_session

    out: TrafficMirrorSessionSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.traffic_mirror_session._deserialize_ec2_query(child))
    return out

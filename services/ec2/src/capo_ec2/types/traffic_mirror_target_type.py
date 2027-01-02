"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficMirrorTargetType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TrafficMirrorTargetType: TypeAlias = Literal[
    "network-interface",
    "network-load-balancer",
    "gateway-load-balancer-endpoint",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TrafficMirrorTargetType:
    return cast(TrafficMirrorTargetType, text)


def _deserialize_ec2_query(el: Element) -> TrafficMirrorTargetType:
    return _from_ec2_query_text(el.text or "")

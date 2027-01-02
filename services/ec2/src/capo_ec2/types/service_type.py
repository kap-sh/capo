"""Generated from Smithy shape ``com.amazonaws.ec2#ServiceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ServiceType: TypeAlias = Literal[
    "Interface",
    "Gateway",
    "GatewayLoadBalancer",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ServiceType:
    return cast(ServiceType, text)


def _deserialize_ec2_query(el: Element) -> ServiceType:
    return _from_ec2_query_text(el.text or "")

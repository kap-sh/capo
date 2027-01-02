"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInterfaceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NetworkInterfaceType: TypeAlias = Literal[
    "interface",
    "natGateway",
    "efa",
    "efa-only",
    "trunk",
    "load_balancer",
    "network_load_balancer",
    "vpc_endpoint",
    "branch",
    "transit_gateway",
    "lambda",
    "quicksight",
    "global_accelerator_managed",
    "api_gateway_managed",
    "gateway_load_balancer",
    "gateway_load_balancer_endpoint",
    "iot_rules_managed",
    "aws_codestar_connections_managed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> NetworkInterfaceType:
    return cast(NetworkInterfaceType, text)


def _deserialize_ec2_query(el: Element) -> NetworkInterfaceType:
    return _from_ec2_query_text(el.text or "")

"""Generated from Smithy shape ``com.amazonaws.ec2#ServiceManaged``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ServiceManaged: TypeAlias = Literal[
    "alb",
    "nlb",
    "rnat",
    "rds",
    "lambda-network-connector",
    "igw-firewall",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ServiceManaged:
    return cast(ServiceManaged, text)


def _deserialize_ec2_query(el: Element) -> ServiceManaged:
    return _from_ec2_query_text(el.text or "")

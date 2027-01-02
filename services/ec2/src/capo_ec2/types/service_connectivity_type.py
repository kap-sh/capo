"""Generated from Smithy shape ``com.amazonaws.ec2#ServiceConnectivityType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ServiceConnectivityType: TypeAlias = Literal[
    "ipv4",
    "ipv6",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ServiceConnectivityType:
    return cast(ServiceConnectivityType, text)


def _deserialize_ec2_query(el: Element) -> ServiceConnectivityType:
    return _from_ec2_query_text(el.text or "")

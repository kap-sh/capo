"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkFirewallConnectivityType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NetworkFirewallConnectivityType: TypeAlias = Literal[
    "flexible",
    "outbound-only",
    "bidirectional",
    "exclude",
    "az-unsupported",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> NetworkFirewallConnectivityType:
    return cast(NetworkFirewallConnectivityType, text)


def _deserialize_ec2_query(el: Element) -> NetworkFirewallConnectivityType:
    return _from_ec2_query_text(el.text or "")

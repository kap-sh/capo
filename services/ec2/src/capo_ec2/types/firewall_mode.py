"""Generated from Smithy shape ``com.amazonaws.ec2#FirewallMode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FirewallMode: TypeAlias = Literal[
    "monitor",
    "enforce",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> FirewallMode:
    return cast(FirewallMode, text)


def _deserialize_ec2_query(el: Element) -> FirewallMode:
    return _from_ec2_query_text(el.text or "")

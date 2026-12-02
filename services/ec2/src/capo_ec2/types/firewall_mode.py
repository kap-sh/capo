"""Generated from Smithy shape ``com.amazonaws.ec2#FirewallMode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FirewallMode: TypeAlias = Literal[
    "monitor",
    "enforce",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: FirewallMode) -> str:
    return value


def from_ec2_query_text(text: str) -> FirewallMode:
    return cast(FirewallMode, text)


def serialize_ec2_query(
    value: FirewallMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> FirewallMode:
    return from_ec2_query_text(el.text or "")

"""Generated from Smithy shape ``com.amazonaws.ec2#FirewallOnboardingStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FirewallOnboardingStatus: TypeAlias = Literal[
    "pending",
    "active",
    "disabling",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: FirewallOnboardingStatus) -> str:
    return value


def from_ec2_query_text(text: str) -> FirewallOnboardingStatus:
    return cast(FirewallOnboardingStatus, text)


def serialize_ec2_query(
    value: FirewallOnboardingStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> FirewallOnboardingStatus:
    return from_ec2_query_text(el.text or "")

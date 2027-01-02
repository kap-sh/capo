"""Generated from Smithy shape ``com.amazonaws.ec2#FirewallOnboardingStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FirewallOnboardingStatus: TypeAlias = Literal[
    "pending",
    "active",
    "disabling",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> FirewallOnboardingStatus:
    return cast(FirewallOnboardingStatus, text)


def _deserialize_ec2_query(el: Element) -> FirewallOnboardingStatus:
    return _from_ec2_query_text(el.text or "")

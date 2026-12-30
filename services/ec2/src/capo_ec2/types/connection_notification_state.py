"""Generated from Smithy shape ``com.amazonaws.ec2#ConnectionNotificationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ConnectionNotificationState: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> ConnectionNotificationState:
    return cast(ConnectionNotificationState, text)


def deserialize_ec2_query(el: Element) -> ConnectionNotificationState:
    return from_ec2_query_text(el.text or "")

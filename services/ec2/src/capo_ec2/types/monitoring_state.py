"""Generated from Smithy shape ``com.amazonaws.ec2#MonitoringState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

MonitoringState: TypeAlias = Literal[
    "disabled",
    "disabling",
    "enabled",
    "pending",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> MonitoringState:
    return cast(MonitoringState, text)


def _deserialize_ec2_query(el: Element) -> MonitoringState:
    return _from_ec2_query_text(el.text or "")

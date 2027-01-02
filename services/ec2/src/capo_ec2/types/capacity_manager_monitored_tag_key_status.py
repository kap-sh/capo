"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityManagerMonitoredTagKeyStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityManagerMonitoredTagKeyStatus: TypeAlias = Literal[
    "activating",
    "activated",
    "deactivating",
    "suspended",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> CapacityManagerMonitoredTagKeyStatus:
    return cast(CapacityManagerMonitoredTagKeyStatus, text)


def _deserialize_ec2_query(el: Element) -> CapacityManagerMonitoredTagKeyStatus:
    return _from_ec2_query_text(el.text or "")

"""Generated from Smithy shape ``com.amazonaws.ec2#EventCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EventCode: TypeAlias = Literal[
    "instance-reboot",
    "system-reboot",
    "system-maintenance",
    "instance-retirement",
    "instance-stop",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> EventCode:
    return cast(EventCode, text)


def _deserialize_ec2_query(el: Element) -> EventCode:
    return _from_ec2_query_text(el.text or "")

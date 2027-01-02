"""Generated from Smithy shape ``com.amazonaws.ec2#MacModificationTaskType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

MacModificationTaskType: TypeAlias = Literal[
    "sip-modification",
    "volume-ownership-delegation",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> MacModificationTaskType:
    return cast(MacModificationTaskType, text)


def _deserialize_ec2_query(el: Element) -> MacModificationTaskType:
    return _from_ec2_query_text(el.text or "")

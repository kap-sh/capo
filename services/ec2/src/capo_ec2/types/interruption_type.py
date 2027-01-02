"""Generated from Smithy shape ``com.amazonaws.ec2#InterruptionType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InterruptionType: TypeAlias = Literal["adhoc",]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> InterruptionType:
    return cast(InterruptionType, text)


def _deserialize_ec2_query(el: Element) -> InterruptionType:
    return _from_ec2_query_text(el.text or "")

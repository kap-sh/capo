"""Generated from Smithy shape ``com.amazonaws.ec2#StatusName``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

StatusName: TypeAlias = Literal["reachability",]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> StatusName:
    return cast(StatusName, text)


def _deserialize_ec2_query(el: Element) -> StatusName:
    return _from_ec2_query_text(el.text or "")

"""Generated from Smithy shape ``com.amazonaws.ec2#MaxRulesUpdateStatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

MaxRulesUpdateStatusCode: TypeAlias = Literal[
    "modify-in-progress",
    "modify-complete",
    "modify-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> MaxRulesUpdateStatusCode:
    return cast(MaxRulesUpdateStatusCode, text)


def _deserialize_ec2_query(el: Element) -> MaxRulesUpdateStatusCode:
    return _from_ec2_query_text(el.text or "")

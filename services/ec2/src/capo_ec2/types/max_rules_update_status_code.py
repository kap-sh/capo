"""Generated from Smithy shape ``com.amazonaws.ec2#MaxRulesUpdateStatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

MaxRulesUpdateStatusCode: TypeAlias = Literal[
    "modify-in-progress",
    "modify-complete",
    "modify-failed",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: MaxRulesUpdateStatusCode) -> str:
    return value


def from_ec2_query_text(text: str) -> MaxRulesUpdateStatusCode:
    return cast(MaxRulesUpdateStatusCode, text)


def serialize_ec2_query(
    value: MaxRulesUpdateStatusCode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> MaxRulesUpdateStatusCode:
    return from_ec2_query_text(el.text or "")

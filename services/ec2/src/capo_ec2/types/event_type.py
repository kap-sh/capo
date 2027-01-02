"""Generated from Smithy shape ``com.amazonaws.ec2#EventType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EventType: TypeAlias = Literal[
    "instanceChange",
    "fleetRequestChange",
    "error",
    "information",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: EventType) -> str:
    return value


def _from_ec2_query_text(text: str) -> EventType:
    return cast(EventType, text)


def _serialize_ec2_query(
    value: EventType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> EventType:
    return _from_ec2_query_text(el.text or "")

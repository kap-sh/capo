"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TrafficType: TypeAlias = Literal[
    "ACCEPT",
    "REJECT",
    "ALL",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: TrafficType) -> str:
    return value


def _from_ec2_query_text(text: str) -> TrafficType:
    return cast(TrafficType, text)


def _serialize_ec2_query(
    value: TrafficType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> TrafficType:
    return _from_ec2_query_text(el.text or "")

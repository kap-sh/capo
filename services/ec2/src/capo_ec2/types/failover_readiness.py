"""Generated from Smithy shape ``com.amazonaws.ec2#FailoverReadiness``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FailoverReadiness: TypeAlias = Literal[
    "ready",
    "not-ready",
    "insufficient-data",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: FailoverReadiness) -> str:
    return value


def from_ec2_query_text(text: str) -> FailoverReadiness:
    return cast(FailoverReadiness, text)


def serialize_ec2_query(
    value: FailoverReadiness, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> FailoverReadiness:
    return from_ec2_query_text(el.text or "")

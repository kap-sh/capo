"""Generated from Smithy shape ``com.amazonaws.ec2#TrimState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TrimState: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: TrimState) -> str:
    return value


def from_ec2_query_text(text: str) -> TrimState:
    return cast(TrimState, text)


def serialize_ec2_query(
    value: TrimState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> TrimState:
    return from_ec2_query_text(el.text or "")

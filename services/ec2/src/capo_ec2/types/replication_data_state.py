"""Generated from Smithy shape ``com.amazonaws.ec2#ReplicationDataState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ReplicationDataState: TypeAlias = Literal[
    "in-sync",
    "out-of-sync",
    "catching-up",
    "insufficient-data",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: ReplicationDataState) -> str:
    return value


def from_ec2_query_text(text: str) -> ReplicationDataState:
    return cast(ReplicationDataState, text)


def serialize_ec2_query(
    value: ReplicationDataState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> ReplicationDataState:
    return from_ec2_query_text(el.text or "")

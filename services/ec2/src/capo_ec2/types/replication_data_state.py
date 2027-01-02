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
def _from_ec2_query_text(text: str) -> ReplicationDataState:
    return cast(ReplicationDataState, text)


def _deserialize_ec2_query(el: Element) -> ReplicationDataState:
    return _from_ec2_query_text(el.text or "")

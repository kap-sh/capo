"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeStatusName``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VolumeStatusName: TypeAlias = Literal[
    "io-enabled",
    "io-performance",
    "initialization-state",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VolumeStatusName:
    return cast(VolumeStatusName, text)


def _deserialize_ec2_query(el: Element) -> VolumeStatusName:
    return _from_ec2_query_text(el.text or "")

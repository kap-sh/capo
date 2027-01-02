"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeModificationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VolumeModificationState: TypeAlias = Literal[
    "modifying",
    "optimizing",
    "completed",
    "failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VolumeModificationState:
    return cast(VolumeModificationState, text)


def _deserialize_ec2_query(el: Element) -> VolumeModificationState:
    return _from_ec2_query_text(el.text or "")

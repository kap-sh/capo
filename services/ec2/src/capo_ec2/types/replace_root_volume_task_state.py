"""Generated from Smithy shape ``com.amazonaws.ec2#ReplaceRootVolumeTaskState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ReplaceRootVolumeTaskState: TypeAlias = Literal[
    "pending",
    "in-progress",
    "failing",
    "succeeded",
    "failed",
    "failed-detached",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ReplaceRootVolumeTaskState:
    return cast(ReplaceRootVolumeTaskState, text)


def _deserialize_ec2_query(el: Element) -> ReplaceRootVolumeTaskState:
    return _from_ec2_query_text(el.text or "")

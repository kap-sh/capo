"""Generated from Smithy shape ``com.amazonaws.ec2#MacModificationTaskState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

MacModificationTaskState: TypeAlias = Literal[
    "successful",
    "failed",
    "in-progress",
    "pending",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> MacModificationTaskState:
    return cast(MacModificationTaskState, text)


def _deserialize_ec2_query(el: Element) -> MacModificationTaskState:
    return _from_ec2_query_text(el.text or "")

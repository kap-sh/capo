"""Generated from Smithy shape ``com.amazonaws.ec2#BundleTaskState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

BundleTaskState: TypeAlias = Literal[
    "pending",
    "waiting-for-shutdown",
    "bundling",
    "storing",
    "cancelling",
    "complete",
    "failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> BundleTaskState:
    return cast(BundleTaskState, text)


def deserialize_ec2_query(el: Element) -> BundleTaskState:
    return from_ec2_query_text(el.text or "")

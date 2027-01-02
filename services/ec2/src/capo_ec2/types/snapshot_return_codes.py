"""Generated from Smithy shape ``com.amazonaws.ec2#SnapshotReturnCodes``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SnapshotReturnCodes: TypeAlias = Literal[
    "success",
    "skipped",
    "missing-permissions",
    "internal-error",
    "client-error",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> SnapshotReturnCodes:
    return cast(SnapshotReturnCodes, text)


def _deserialize_ec2_query(el: Element) -> SnapshotReturnCodes:
    return _from_ec2_query_text(el.text or "")

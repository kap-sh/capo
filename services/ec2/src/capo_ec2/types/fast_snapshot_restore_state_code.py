"""Generated from Smithy shape ``com.amazonaws.ec2#FastSnapshotRestoreStateCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FastSnapshotRestoreStateCode: TypeAlias = Literal[
    "enabling",
    "optimizing",
    "enabled",
    "disabling",
    "disabled",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> FastSnapshotRestoreStateCode:
    return cast(FastSnapshotRestoreStateCode, text)


def _deserialize_ec2_query(el: Element) -> FastSnapshotRestoreStateCode:
    return _from_ec2_query_text(el.text or "")

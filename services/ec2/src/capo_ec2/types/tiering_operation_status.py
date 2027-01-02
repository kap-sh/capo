"""Generated from Smithy shape ``com.amazonaws.ec2#TieringOperationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TieringOperationStatus: TypeAlias = Literal[
    "archival-in-progress",
    "archival-completed",
    "archival-failed",
    "temporary-restore-in-progress",
    "temporary-restore-completed",
    "temporary-restore-failed",
    "permanent-restore-in-progress",
    "permanent-restore-completed",
    "permanent-restore-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TieringOperationStatus:
    return cast(TieringOperationStatus, text)


def _deserialize_ec2_query(el: Element) -> TieringOperationStatus:
    return _from_ec2_query_text(el.text or "")

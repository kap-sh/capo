"""Generated from Smithy shape ``com.amazonaws.rds#GlobalClusterMemberSynchronizationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

GlobalClusterMemberSynchronizationStatus: TypeAlias = Literal[
    "connected",
    "pending-resync",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> GlobalClusterMemberSynchronizationStatus:
    return cast(GlobalClusterMemberSynchronizationStatus, text)


def _deserialize_query(el: Element) -> GlobalClusterMemberSynchronizationStatus:
    return _from_query_text(el.text or "")

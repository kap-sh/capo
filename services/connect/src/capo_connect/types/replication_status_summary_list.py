"""Generated from Smithy shape ``com.amazonaws.connect#ReplicationStatusSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.replication_status_summary

ReplicationStatusSummaryList: TypeAlias = list[
    "capo_connect.types.replication_status_summary.ReplicationStatusSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReplicationStatusSummaryList:
    import capo_connect.types.replication_status_summary

    out: ReplicationStatusSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.replication_status_summary._deserialize_json(item)
        )
    return out

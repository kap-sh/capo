"""Generated from Smithy shape ``com.amazonaws.ecr#ReplicationBackfillSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.replication_backfill_summary

ReplicationBackfillSummaryList: TypeAlias = list[
    "capo_ecr.types.replication_backfill_summary.ReplicationBackfillSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicationBackfillSummaryList:
    import capo_ecr.types.replication_backfill_summary

    out: ReplicationBackfillSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr.types.replication_backfill_summary._deserialize_aws_json_1_1(item)
        )
    return out

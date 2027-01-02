"""Generated from Smithy shape ``com.amazonaws.ecr#ReplicationBackfillResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.replication_backfill_result

ReplicationBackfillResultList: TypeAlias = list[
    "capo_ecr.types.replication_backfill_result.ReplicationBackfillResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReplicationBackfillResultList:
    import capo_ecr.types.replication_backfill_result

    out: ReplicationBackfillResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr.types.replication_backfill_result._deserialize_aws_json_1_1(item)
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.migrationhub#ProgressUpdateStreamSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub.types.progress_update_stream_summary

ProgressUpdateStreamSummaryList: TypeAlias = list[
    "capo_migration_hub.types.progress_update_stream_summary.ProgressUpdateStreamSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProgressUpdateStreamSummaryList:
    import capo_migration_hub.types.progress_update_stream_summary

    out: ProgressUpdateStreamSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migration_hub.types.progress_update_stream_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out

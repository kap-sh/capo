"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#DataIngestionJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lookoutequipment.types.data_ingestion_job_summary

DataIngestionJobSummaries: TypeAlias = list[
    "capo_lookoutequipment.types.data_ingestion_job_summary.DataIngestionJobSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DataIngestionJobSummaries:
    import capo_lookoutequipment.types.data_ingestion_job_summary

    out: DataIngestionJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lookoutequipment.types.data_ingestion_job_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out

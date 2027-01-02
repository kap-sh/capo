"""Generated from Smithy shape ``com.amazonaws.personalize#DatasetImportJobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.dataset_import_job_summary

DatasetImportJobs: TypeAlias = list[
    "capo_personalize.types.dataset_import_job_summary.DatasetImportJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DatasetImportJobs:
    import capo_personalize.types.dataset_import_job_summary

    out: DatasetImportJobs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.dataset_import_job_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out

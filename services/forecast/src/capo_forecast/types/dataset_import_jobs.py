"""Generated from Smithy shape ``com.amazonaws.forecast#DatasetImportJobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.dataset_import_job_summary

DatasetImportJobs: TypeAlias = list[
    "capo_forecast.types.dataset_import_job_summary.DatasetImportJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DatasetImportJobs:
    import capo_forecast.types.dataset_import_job_summary

    out: DatasetImportJobs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.dataset_import_job_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out

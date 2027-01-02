"""Generated from Smithy shape ``com.amazonaws.sagemaker#JobConfigSchemas``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.job_config_schema_version_summary

JobConfigSchemas: TypeAlias = list[
    "capo_sagemaker.types.job_config_schema_version_summary.JobConfigSchemaVersionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> JobConfigSchemas:
    import capo_sagemaker.types.job_config_schema_version_summary

    out: JobConfigSchemas = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.job_config_schema_version_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeJobSchemaVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.job_category
    import capo_sagemaker.types.job_config_document
    import capo_sagemaker.types.job_schema_version


class DescribeJobSchemaVersionResponse(TypedDict, closed=True):
    job_category: NotRequired["capo_sagemaker.types.job_category.JobCategory"]
    """<p>The category of the job schema.</p>"""
    job_config_schema_version: NotRequired[
        "capo_sagemaker.types.job_schema_version.JobSchemaVersion"
    ]
    """<p>The version of the schema.</p>"""
    job_config_schema: NotRequired[
        "capo_sagemaker.types.job_config_document.JobConfigDocument"
    ]
    """<p>The JSON schema document that defines the structure of the job configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeJobSchemaVersionResponse:
    out: DescribeJobSchemaVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobCategory") is not None:
        import capo_sagemaker.types.job_category

        out["job_category"] = (
            capo_sagemaker.types.job_category._deserialize_aws_json_1_1(
                data["JobCategory"]
            )
        )
    if data.get("JobConfigSchemaVersion") is not None:
        out["job_config_schema_version"] = data["JobConfigSchemaVersion"]
    if data.get("JobConfigSchema") is not None:
        out["job_config_schema"] = data["JobConfigSchema"]
    return out

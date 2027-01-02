"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListJobSchemaVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.job_config_schemas
    import capo_sagemaker.types.next_token


class ListJobSchemaVersionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, this token retrieves the next set of results.</p>"""
    job_config_schemas: NotRequired[
        "capo_sagemaker.types.job_config_schemas.JobConfigSchemas"
    ]
    """<p>An array of <code>JobConfigSchemaVersionSummary</code> objects listing the available schema versions.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListJobSchemaVersionsResponse:
    out: ListJobSchemaVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("JobConfigSchemas") is not None:
        import capo_sagemaker.types.job_config_schemas

        out["job_config_schemas"] = (
            capo_sagemaker.types.job_config_schemas._deserialize_aws_json_1_1(
                data["JobConfigSchemas"]
            )
        )
    return out

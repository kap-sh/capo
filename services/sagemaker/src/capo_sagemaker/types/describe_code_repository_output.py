"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeCodeRepositoryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.code_repository_arn
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.git_config
    import capo_sagemaker.types.last_modified_time


class DescribeCodeRepositoryOutput(TypedDict, closed=True):
    code_repository_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the Git repository.</p>"""
    code_repository_arn: NotRequired[
        "capo_sagemaker.types.code_repository_arn.CodeRepositoryArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Git repository.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>The date and time that the repository was created.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>The date and time that the repository was last changed.</p>"""
    git_config: NotRequired["capo_sagemaker.types.git_config.GitConfig"]
    """<p>Configuration details about the repository, including the URL where the repository is located, the default branch, and the Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the credentials used to access the repository.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCodeRepositoryOutput:
    out: DescribeCodeRepositoryOutput = {}  # type: ignore[typeddict-item]
    if data.get("CodeRepositoryName") is not None:
        out["code_repository_name"] = data["CodeRepositoryName"]
    if data.get("CodeRepositoryArn") is not None:
        out["code_repository_arn"] = data["CodeRepositoryArn"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("GitConfig") is not None:
        import capo_sagemaker.types.git_config

        out["git_config"] = capo_sagemaker.types.git_config._deserialize_aws_json_1_1(
            data["GitConfig"]
        )
    return out

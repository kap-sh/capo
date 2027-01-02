"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProjectConfigDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_arn
    import capo_sagemaker.types.project_repository_url
    import capo_sagemaker.types.project_status_message
    import capo_sagemaker.types.repository_config


class ProjectConfigDetails(TypedDict, closed=True):
    repository_config: NotRequired[
        "capo_sagemaker.types.repository_config.RepositoryConfig"
    ]
    """<p>The source code repository for the project.</p>"""
    repository_url: NotRequired[
        "capo_sagemaker.types.project_repository_url.ProjectRepositoryUrl"
    ]
    """<p>The HTTPS clone URL of the project's source code repository.</p>"""
    leaderboard_arn: NotRequired["capo_sagemaker.types.leaderboard_arn.LeaderboardArn"]
    """<p>The Amazon Resource Name (ARN) of the project's leaderboard.</p>"""
    status_message: NotRequired[
        "capo_sagemaker.types.project_status_message.ProjectStatusMessage"
    ]
    """<p>The reason that the project failed to be created. SageMaker returns this only when project creation fails.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProjectConfigDetails:
    out: ProjectConfigDetails = {}  # type: ignore[typeddict-item]
    if data.get("RepositoryConfig") is not None:
        import capo_sagemaker.types.repository_config

        out["repository_config"] = (
            capo_sagemaker.types.repository_config._deserialize_aws_json_1_1(
                data["RepositoryConfig"]
            )
        )
    if data.get("RepositoryUrl") is not None:
        out["repository_url"] = data["RepositoryUrl"]
    if data.get("LeaderboardArn") is not None:
        out["leaderboard_arn"] = data["LeaderboardArn"]
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out

"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProjectConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_arn
    import capo_sagemaker.types.repository_config


class ProjectConfig(TypedDict, closed=True):
    repository_config: NotRequired[
        "capo_sagemaker.types.repository_config.RepositoryConfig"
    ]
    """<p>The source code repository for the project. If you don't specify a repository, SageMaker creates an Amazon Web Services CodeCommit repository named <code>sagemaker-</code> followed by the project ID.</p>"""
    leaderboard_arn: NotRequired["capo_sagemaker.types.leaderboard_arn.LeaderboardArn"]
    """<p>The Amazon Resource Name (ARN) of an existing leaderboard to use for the project. If you don't specify a leaderboard, SageMaker creates one.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ProjectConfig) -> dict:
    out: dict = {}
    if "repository_config" in value:
        import capo_sagemaker.types.repository_config

        out["RepositoryConfig"] = (
            capo_sagemaker.types.repository_config.serialize_aws_json_1_1(
                value["repository_config"]
            )
        )
    if "leaderboard_arn" in value:
        out["LeaderboardArn"] = value["leaderboard_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ProjectConfig:
    out: ProjectConfig = {}  # type: ignore[typeddict-item]
    if data.get("RepositoryConfig") is not None:
        import capo_sagemaker.types.repository_config

        out["repository_config"] = (
            capo_sagemaker.types.repository_config.deserialize_aws_json_1_1(
                data["RepositoryConfig"]
            )
        )
    if data.get("LeaderboardArn") is not None:
        out["leaderboard_arn"] = data["LeaderboardArn"]
    return out

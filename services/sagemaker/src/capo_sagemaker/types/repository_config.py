"""Generated from Smithy shape ``com.amazonaws.sagemaker#RepositoryConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.code_commit_config


class RepositoryConfig(TypedDict, closed=True):
    code_commit_config: NotRequired[
        "capo_sagemaker.types.code_commit_config.CodeCommitConfig"
    ]
    """<p>An existing Amazon Web Services CodeCommit repository to use for the project.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RepositoryConfig) -> dict:
    out: dict = {}
    if "code_commit_config" in value:
        import capo_sagemaker.types.code_commit_config

        out["CodeCommitConfig"] = (
            capo_sagemaker.types.code_commit_config._serialize_aws_json_1_1(
                value["code_commit_config"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> RepositoryConfig:
    out: RepositoryConfig = {}  # type: ignore[typeddict-item]
    if data.get("CodeCommitConfig") is not None:
        import capo_sagemaker.types.code_commit_config

        out["code_commit_config"] = (
            capo_sagemaker.types.code_commit_config._deserialize_aws_json_1_1(
                data["CodeCommitConfig"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.sagemaker#CodeCommitConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.code_commit_repository_name


class CodeCommitConfig(TypedDict, closed=True):
    repository_name: NotRequired[
        "capo_sagemaker.types.code_commit_repository_name.CodeCommitRepositoryName"
    ]
    """<p>The name of an existing CodeCommit repository in your account.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CodeCommitConfig) -> dict:
    out: dict = {}
    if "repository_name" in value:
        out["RepositoryName"] = value["repository_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> CodeCommitConfig:
    out: CodeCommitConfig = {}  # type: ignore[typeddict-item]
    if data.get("RepositoryName") is not None:
        out["repository_name"] = data["RepositoryName"]
    return out

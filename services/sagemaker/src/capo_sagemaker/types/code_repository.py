"""Generated from Smithy shape ``com.amazonaws.sagemaker#CodeRepository``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.repository_url


class CodeRepository(TypedDict, closed=True):
    repository_url: NotRequired["capo_sagemaker.types.repository_url.RepositoryUrl"]
    """<p>The URL of the Git repository.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CodeRepository) -> dict:
    out: dict = {}
    if "repository_url" in value:
        out["RepositoryUrl"] = value["repository_url"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> CodeRepository:
    out: CodeRepository = {}  # type: ignore[typeddict-item]
    if data.get("RepositoryUrl") is not None:
        out["repository_url"] = data["RepositoryUrl"]
    return out

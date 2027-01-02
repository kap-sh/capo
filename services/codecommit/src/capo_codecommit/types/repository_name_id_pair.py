"""Generated from Smithy shape ``com.amazonaws.codecommit#RepositoryNameIdPair``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.repository_id
    import capo_codecommit.types.repository_name


class RepositoryNameIdPair(TypedDict, closed=True):
    repository_name: NotRequired["capo_codecommit.types.repository_name.RepositoryName"]
    """<p>The name associated with the repository.</p>"""
    repository_id: NotRequired["capo_codecommit.types.repository_id.RepositoryId"]
    """<p>The ID associated with the repository.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RepositoryNameIdPair:
    out: RepositoryNameIdPair = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("repositoryId") is not None:
        out["repository_id"] = data["repositoryId"]
    return out

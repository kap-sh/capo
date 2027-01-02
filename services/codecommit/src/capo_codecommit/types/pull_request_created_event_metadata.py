"""Generated from Smithy shape ``com.amazonaws.codecommit#PullRequestCreatedEventMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.commit_id
    import capo_codecommit.types.repository_name


class PullRequestCreatedEventMetadata(TypedDict, closed=True):
    repository_name: NotRequired["capo_codecommit.types.repository_name.RepositoryName"]
    """<p>The name of the repository where the pull request was created.</p>"""
    source_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The commit ID on the source branch used when the pull request was created.</p>"""
    destination_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The commit ID of the tip of the branch specified as the destination branch when the pull request was created.</p>"""
    merge_base: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The commit ID of the most recent commit that the source branch and the destination branch have in common.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PullRequestCreatedEventMetadata:
    out: PullRequestCreatedEventMetadata = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("sourceCommitId") is not None:
        out["source_commit_id"] = data["sourceCommitId"]
    if data.get("destinationCommitId") is not None:
        out["destination_commit_id"] = data["destinationCommitId"]
    if data.get("mergeBase") is not None:
        out["merge_base"] = data["mergeBase"]
    return out

"""Generated from Smithy shape ``com.amazonaws.codecommit#PullRequestSourceReferenceUpdatedEventMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.commit_id
    import capo_codecommit.types.repository_name


class PullRequestSourceReferenceUpdatedEventMetadata(TypedDict, closed=True):
    repository_name: NotRequired["capo_codecommit.types.repository_name.RepositoryName"]
    """<p>The name of the repository where the pull request was updated.</p>"""
    before_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The full commit ID of the commit in the destination branch that was the tip of the branch at the time the pull request was updated.</p>"""
    after_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The full commit ID of the commit in the source branch that was the tip of the branch at the time the pull request was updated.</p>"""
    merge_base: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The commit ID of the most recent commit that the source branch and the destination branch have in common.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> PullRequestSourceReferenceUpdatedEventMetadata:
    out: PullRequestSourceReferenceUpdatedEventMetadata = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("beforeCommitId") is not None:
        out["before_commit_id"] = data["beforeCommitId"]
    if data.get("afterCommitId") is not None:
        out["after_commit_id"] = data["afterCommitId"]
    if data.get("mergeBase") is not None:
        out["merge_base"] = data["mergeBase"]
    return out

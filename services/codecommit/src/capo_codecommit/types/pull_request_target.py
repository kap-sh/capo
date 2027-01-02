"""Generated from Smithy shape ``com.amazonaws.codecommit#PullRequestTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.commit_id
    import capo_codecommit.types.merge_metadata
    import capo_codecommit.types.reference_name
    import capo_codecommit.types.repository_name


class PullRequestTarget(TypedDict, closed=True):
    repository_name: NotRequired["capo_codecommit.types.repository_name.RepositoryName"]
    """<p>The name of the repository that contains the pull request source and destination branches.</p>"""
    source_reference: NotRequired["capo_codecommit.types.reference_name.ReferenceName"]
    """<p>The branch of the repository that contains the changes for the pull request. Also known as the source branch.</p>"""
    destination_reference: NotRequired[
        "capo_codecommit.types.reference_name.ReferenceName"
    ]
    """<p>The branch of the repository where the pull request changes are merged. Also known as the destination branch. </p>"""
    destination_commit: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The full commit ID that is the tip of the destination branch. This is the commit where the pull request was or will be merged.</p>"""
    source_commit: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The full commit ID of the tip of the source branch used to create the pull request. If the pull request branch is updated by a push while the pull request is open, the commit ID changes to reflect the new tip of the branch.</p>"""
    merge_base: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The commit ID of the most recent commit that the source branch and the destination branch have in common.</p>"""
    merge_metadata: NotRequired["capo_codecommit.types.merge_metadata.MergeMetadata"]
    """<p>Returns metadata about the state of the merge, including whether the merge has been made.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PullRequestTarget:
    out: PullRequestTarget = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("sourceReference") is not None:
        out["source_reference"] = data["sourceReference"]
    if data.get("destinationReference") is not None:
        out["destination_reference"] = data["destinationReference"]
    if data.get("destinationCommit") is not None:
        out["destination_commit"] = data["destinationCommit"]
    if data.get("sourceCommit") is not None:
        out["source_commit"] = data["sourceCommit"]
    if data.get("mergeBase") is not None:
        out["merge_base"] = data["mergeBase"]
    if data.get("mergeMetadata") is not None:
        import capo_codecommit.types.merge_metadata

        out["merge_metadata"] = (
            capo_codecommit.types.merge_metadata._deserialize_aws_json_1_1(
                data["mergeMetadata"]
            )
        )
    return out

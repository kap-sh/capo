"""Generated from Smithy shape ``com.amazonaws.codecommit#PostCommentForPullRequestOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.comment
    import capo_codecommit.types.commit_id
    import capo_codecommit.types.location
    import capo_codecommit.types.object_id
    import capo_codecommit.types.pull_request_id
    import capo_codecommit.types.repository_name


class PostCommentForPullRequestOutput(TypedDict, closed=True):
    repository_name: NotRequired["capo_codecommit.types.repository_name.RepositoryName"]
    """<p>The name of the repository where you posted a comment on a pull request.</p>"""
    pull_request_id: NotRequired["capo_codecommit.types.pull_request_id.PullRequestId"]
    """<p>The system-generated ID of the pull request. </p>"""
    before_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The full commit ID of the commit in the source branch used to create the pull request, or in the case of an updated pull request, the full commit ID of the commit used to update the pull request.</p>"""
    after_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The full commit ID of the commit in the destination branch where the pull request is merged.</p>"""
    before_blob_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>In the directionality of the pull request, the blob ID of the before blob.</p>"""
    after_blob_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>In the directionality of the pull request, the blob ID of the after blob.</p>"""
    location: NotRequired["capo_codecommit.types.location.Location"]
    """<p>The location of the change where you posted your comment.</p>"""
    comment: NotRequired["capo_codecommit.types.comment.Comment"]
    """<p>The content of the comment you posted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PostCommentForPullRequestOutput:
    out: PostCommentForPullRequestOutput = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("pullRequestId") is not None:
        out["pull_request_id"] = data["pullRequestId"]
    if data.get("beforeCommitId") is not None:
        out["before_commit_id"] = data["beforeCommitId"]
    if data.get("afterCommitId") is not None:
        out["after_commit_id"] = data["afterCommitId"]
    if data.get("beforeBlobId") is not None:
        out["before_blob_id"] = data["beforeBlobId"]
    if data.get("afterBlobId") is not None:
        out["after_blob_id"] = data["afterBlobId"]
    if data.get("location") is not None:
        import capo_codecommit.types.location

        out["location"] = capo_codecommit.types.location._deserialize_aws_json_1_1(
            data["location"]
        )
    if data.get("comment") is not None:
        import capo_codecommit.types.comment

        out["comment"] = capo_codecommit.types.comment._deserialize_aws_json_1_1(
            data["comment"]
        )
    return out

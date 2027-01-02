"""Generated from Smithy shape ``com.amazonaws.codecommit#CommentsForPullRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.comments
    import capo_codecommit.types.commit_id
    import capo_codecommit.types.location
    import capo_codecommit.types.object_id
    import capo_codecommit.types.pull_request_id
    import capo_codecommit.types.repository_name


class CommentsForPullRequest(TypedDict, closed=True):
    pull_request_id: NotRequired["capo_codecommit.types.pull_request_id.PullRequestId"]
    """<p>The system-generated ID of the pull request.</p>"""
    repository_name: NotRequired["capo_codecommit.types.repository_name.RepositoryName"]
    """<p>The name of the repository that contains the pull request.</p>"""
    before_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The full commit ID of the commit that was the tip of the destination branch when the pull request was created. This commit is superceded by the after commit in the source branch when and if you merge the source branch into the destination branch.</p>"""
    after_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The full commit ID of the commit that was the tip of the source branch at the time the comment was made. </p>"""
    before_blob_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The full blob ID of the file on which you want to comment on the destination commit.</p>"""
    after_blob_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The full blob ID of the file on which you want to comment on the source commit.</p>"""
    location: NotRequired["capo_codecommit.types.location.Location"]
    """<p>Location information about the comment on the pull request, including the file name, line number, and whether the version of the file where the comment was made is BEFORE (destination branch) or AFTER (source branch).</p>"""
    comments: NotRequired["capo_codecommit.types.comments.Comments"]
    """<p>An array of comment objects. Each comment object contains information about a comment on the pull request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CommentsForPullRequest:
    out: CommentsForPullRequest = {}  # type: ignore[typeddict-item]
    if data.get("pullRequestId") is not None:
        out["pull_request_id"] = data["pullRequestId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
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
    if data.get("comments") is not None:
        import capo_codecommit.types.comments

        out["comments"] = capo_codecommit.types.comments._deserialize_aws_json_1_1(
            data["comments"]
        )
    return out

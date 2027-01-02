"""Generated from Smithy shape ``com.amazonaws.codecommit#PostCommentForComparedCommitOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.comment
    import capo_codecommit.types.commit_id
    import capo_codecommit.types.location
    import capo_codecommit.types.object_id
    import capo_codecommit.types.repository_name


class PostCommentForComparedCommitOutput(TypedDict, closed=True):
    repository_name: NotRequired["capo_codecommit.types.repository_name.RepositoryName"]
    """<p>The name of the repository where you posted a comment on the comparison between commits.</p>"""
    before_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>In the directionality you established, the full commit ID of the before commit.</p>"""
    after_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>In the directionality you established, the full commit ID of the after commit.</p>"""
    before_blob_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>In the directionality you established, the blob ID of the before blob.</p>"""
    after_blob_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>In the directionality you established, the blob ID of the after blob.</p>"""
    location: NotRequired["capo_codecommit.types.location.Location"]
    """<p>The location of the comment in the comparison between the two commits.</p>"""
    comment: NotRequired["capo_codecommit.types.comment.Comment"]
    """<p>The content of the comment you posted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PostCommentForComparedCommitOutput:
    out: PostCommentForComparedCommitOutput = {}  # type: ignore[typeddict-item]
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
    if data.get("comment") is not None:
        import capo_codecommit.types.comment

        out["comment"] = capo_codecommit.types.comment._deserialize_aws_json_1_1(
            data["comment"]
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.codecommit#Comment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.arn
    import capo_codecommit.types.caller_reactions
    import capo_codecommit.types.client_request_token
    import capo_codecommit.types.comment_id
    import capo_codecommit.types.content
    import capo_codecommit.types.creation_date
    import capo_codecommit.types.is_comment_deleted
    import capo_codecommit.types.last_modified_date
    import capo_codecommit.types.reaction_counts_map


class Comment(TypedDict, closed=True):
    comment_id: NotRequired["capo_codecommit.types.comment_id.CommentId"]
    """<p>The system-generated comment ID.</p>"""
    content: NotRequired["capo_codecommit.types.content.Content"]
    """<p>The content of the comment.</p>"""
    in_reply_to: NotRequired["capo_codecommit.types.comment_id.CommentId"]
    """<p>The ID of the comment for which this comment is a reply, if any.</p>"""
    creation_date: NotRequired["capo_codecommit.types.creation_date.CreationDate"]
    """<p>The date and time the comment was created, in timestamp format.</p>"""
    last_modified_date: NotRequired[
        "capo_codecommit.types.last_modified_date.LastModifiedDate"
    ]
    """<p>The date and time the comment was most recently modified, in timestamp format.</p>"""
    author_arn: NotRequired["capo_codecommit.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the person who posted the comment.</p>"""
    deleted: "capo_codecommit.types.is_comment_deleted.IsCommentDeleted"
    """<p>A Boolean value indicating whether the comment has been deleted.</p>"""
    client_request_token: NotRequired[
        "capo_codecommit.types.client_request_token.ClientRequestToken"
    ]
    """<p>A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be repeated with a changed parameter. If a request is received with the same parameters and a token is included, the request returns information about the initial request that used that token.</p>"""
    caller_reactions: NotRequired[
        "capo_codecommit.types.caller_reactions.CallerReactions"
    ]
    """<p>The emoji reactions to a comment, if any, submitted by the user whose credentials are associated with the call to the API.</p>"""
    reaction_counts: NotRequired[
        "capo_codecommit.types.reaction_counts_map.ReactionCountsMap"
    ]
    """<p>A string to integer map that represents the number of individual users who have responded to a comment with the specified reactions.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Comment:
    out: Comment = {}  # type: ignore[typeddict-item]
    if data.get("commentId") is not None:
        out["comment_id"] = data["commentId"]
    if data.get("content") is not None:
        out["content"] = data["content"]
    if data.get("inReplyTo") is not None:
        out["in_reply_to"] = data["inReplyTo"]
    if data.get("creationDate") is not None:
        import capo_codecommit.types.creation_date

        out["creation_date"] = (
            capo_codecommit.types.creation_date._deserialize_aws_json_1_1(
                data["creationDate"]
            )
        )
    if data.get("lastModifiedDate") is not None:
        import capo_codecommit.types.last_modified_date

        out["last_modified_date"] = (
            capo_codecommit.types.last_modified_date._deserialize_aws_json_1_1(
                data["lastModifiedDate"]
            )
        )
    if data.get("authorArn") is not None:
        out["author_arn"] = data["authorArn"]
    if data.get("deleted") is not None:
        out["deleted"] = data["deleted"]
    else:
        out["deleted"] = False
    if data.get("clientRequestToken") is not None:
        out["client_request_token"] = data["clientRequestToken"]
    if data.get("callerReactions") is not None:
        import capo_codecommit.types.caller_reactions

        out["caller_reactions"] = (
            capo_codecommit.types.caller_reactions._deserialize_aws_json_1_1(
                data["callerReactions"]
            )
        )
    if data.get("reactionCounts") is not None:
        import capo_codecommit.types.reaction_counts_map

        out["reaction_counts"] = (
            capo_codecommit.types.reaction_counts_map._deserialize_aws_json_1_1(
                data["reactionCounts"]
            )
        )
    return out

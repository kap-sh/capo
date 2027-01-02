"""Generated from Smithy shape ``com.amazonaws.codecommit#ReactionForComment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.count
    import capo_codecommit.types.reaction_users_list
    import capo_codecommit.types.reaction_value_formats


class ReactionForComment(TypedDict, closed=True):
    reaction: NotRequired[
        "capo_codecommit.types.reaction_value_formats.ReactionValueFormats"
    ]
    """<p>The reaction for a specified comment.</p>"""
    reaction_users: NotRequired[
        "capo_codecommit.types.reaction_users_list.ReactionUsersList"
    ]
    """<p>The Amazon Resource Names (ARNs) of users who have provided reactions to the comment.</p>"""
    reactions_from_deleted_users_count: NotRequired["capo_codecommit.types.count.Count"]
    """<p>A numerical count of users who reacted with the specified emoji whose identities have been subsequently deleted from IAM. While these IAM users or roles no longer exist, the reactions might still appear in total reaction counts.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReactionForComment:
    out: ReactionForComment = {}  # type: ignore[typeddict-item]
    if data.get("reaction") is not None:
        import capo_codecommit.types.reaction_value_formats

        out["reaction"] = (
            capo_codecommit.types.reaction_value_formats._deserialize_aws_json_1_1(
                data["reaction"]
            )
        )
    if data.get("reactionUsers") is not None:
        import capo_codecommit.types.reaction_users_list

        out["reaction_users"] = (
            capo_codecommit.types.reaction_users_list._deserialize_aws_json_1_1(
                data["reactionUsers"]
            )
        )
    if data.get("reactionsFromDeletedUsersCount") is not None:
        out["reactions_from_deleted_users_count"] = data[
            "reactionsFromDeletedUsersCount"
        ]
    return out

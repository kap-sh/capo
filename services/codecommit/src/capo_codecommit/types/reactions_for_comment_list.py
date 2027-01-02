"""Generated from Smithy shape ``com.amazonaws.codecommit#ReactionsForCommentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.reaction_for_comment

ReactionsForCommentList: TypeAlias = list[
    "capo_codecommit.types.reaction_for_comment.ReactionForComment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReactionsForCommentList:
    import capo_codecommit.types.reaction_for_comment

    out: ReactionsForCommentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecommit.types.reaction_for_comment._deserialize_aws_json_1_1(item)
        )
    return out

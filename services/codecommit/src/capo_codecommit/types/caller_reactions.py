"""Generated from Smithy shape ``com.amazonaws.codecommit#CallerReactions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.reaction_value

CallerReactions: TypeAlias = list["capo_codecommit.types.reaction_value.ReactionValue"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CallerReactions:
    return [item for item in data if item is not None]

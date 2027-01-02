"""Generated from Smithy shape ``com.amazonaws.detective#GraphArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.graph_arn

GraphArnList: TypeAlias = list["capo_detective.types.graph_arn.GraphArn"]


# --- restJson1 ser/de ---
def _serialize_json(value: GraphArnList) -> list:
    return list(value)

"""Generated from Smithy shape ``com.amazonaws.glue#PredecessorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.predecessor

PredecessorList: TypeAlias = list["capo_glue.types.predecessor.Predecessor"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PredecessorList:
    import capo_glue.types.predecessor

    out: PredecessorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.predecessor._deserialize_aws_json_1_1(item))
    return out

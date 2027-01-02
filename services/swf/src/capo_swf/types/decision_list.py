"""Generated from Smithy shape ``com.amazonaws.swf#DecisionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_swf.types.decision

DecisionList: TypeAlias = list["capo_swf.types.decision.Decision"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DecisionList) -> list:
    import capo_swf.types.decision

    out: list = []
    for item in value:
        out.append(capo_swf.types.decision._serialize_aws_json_1_0(item))
    return out

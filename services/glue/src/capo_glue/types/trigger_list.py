"""Generated from Smithy shape ``com.amazonaws.glue#TriggerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.trigger

TriggerList: TypeAlias = list["capo_glue.types.trigger.Trigger"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TriggerList:
    import capo_glue.types.trigger

    out: TriggerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.trigger._deserialize_aws_json_1_1(item))
    return out

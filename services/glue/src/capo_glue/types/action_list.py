"""Generated from Smithy shape ``com.amazonaws.glue#ActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.action

ActionList: TypeAlias = list["capo_glue.types.action.Action"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ActionList) -> list:
    import capo_glue.types.action

    out: list = []
    for item in value:
        out.append(capo_glue.types.action._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ActionList:
    import capo_glue.types.action

    out: ActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.action._deserialize_aws_json_1_1(item))
    return out

"""Generated from Smithy shape ``com.amazonaws.glue#ConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.condition

ConditionList: TypeAlias = list["capo_glue.types.condition.Condition"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConditionList) -> list:
    import capo_glue.types.condition

    out: list = []
    for item in value:
        out.append(capo_glue.types.condition._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ConditionList:
    import capo_glue.types.condition

    out: ConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.condition._deserialize_aws_json_1_1(item))
    return out

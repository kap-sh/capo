"""Generated from Smithy shape ``com.amazonaws.codedeploy#ECSTaskSetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.ecs_task_set

ECSTaskSetList: TypeAlias = list["capo_codedeploy.types.ecs_task_set.ECSTaskSet"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ECSTaskSetList:
    import capo_codedeploy.types.ecs_task_set

    out: ECSTaskSetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.ecs_task_set._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ECSTaskSetList:
    import capo_codedeploy.types.ecs_task_set

    out: ECSTaskSetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.ecs_task_set._deserialize_cbor(item))
    return out

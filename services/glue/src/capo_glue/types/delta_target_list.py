"""Generated from Smithy shape ``com.amazonaws.glue#DeltaTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.delta_target

DeltaTargetList: TypeAlias = list["capo_glue.types.delta_target.DeltaTarget"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeltaTargetList) -> list:
    import capo_glue.types.delta_target

    out: list = []
    for item in value:
        out.append(capo_glue.types.delta_target._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> DeltaTargetList:
    import capo_glue.types.delta_target

    out: DeltaTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.delta_target._deserialize_aws_json_1_1(item))
    return out

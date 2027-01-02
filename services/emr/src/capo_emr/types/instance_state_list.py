"""Generated from Smithy shape ``com.amazonaws.emr#InstanceStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.instance_state

InstanceStateList: TypeAlias = list["capo_emr.types.instance_state.InstanceState"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceStateList) -> list:
    import capo_emr.types.instance_state

    out: list = []
    for item in value:
        out.append(capo_emr.types.instance_state._serialize_aws_json_1_1(item))
    return out

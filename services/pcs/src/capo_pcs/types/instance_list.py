"""Generated from Smithy shape ``com.amazonaws.pcs#InstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pcs.types.instance_config

InstanceList: TypeAlias = list["capo_pcs.types.instance_config.InstanceConfig"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InstanceList) -> list:
    import capo_pcs.types.instance_config

    out: list = []
    for item in value:
        out.append(capo_pcs.types.instance_config._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> InstanceList:
    import capo_pcs.types.instance_config

    out: InstanceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pcs.types.instance_config._deserialize_aws_json_1_0(item))
    return out

"""Generated from Smithy shape ``com.amazonaws.emr#InstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.instance

InstanceList: TypeAlias = list["capo_emr.types.instance.Instance"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceList:
    import capo_emr.types.instance

    out: InstanceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.instance._deserialize_aws_json_1_1(item))
    return out

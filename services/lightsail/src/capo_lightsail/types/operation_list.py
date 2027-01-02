"""Generated from Smithy shape ``com.amazonaws.lightsail#OperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.operation

OperationList: TypeAlias = list["capo_lightsail.types.operation.Operation"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OperationList:
    import capo_lightsail.types.operation

    out: OperationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.operation._deserialize_aws_json_1_1(item))
    return out

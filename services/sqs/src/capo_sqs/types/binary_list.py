"""Generated from Smithy shape ``com.amazonaws.sqs#BinaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sqs.types.binary

BinaryList: TypeAlias = list["capo_sqs.types.binary.Binary"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BinaryList) -> list:
    import capo_sqs.types.binary

    out: list = []
    for item in value:
        out.append(capo_sqs.types.binary._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> BinaryList:
    import capo_sqs.types.binary

    out: BinaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sqs.types.binary._deserialize_aws_json_1_0(item))
    return out

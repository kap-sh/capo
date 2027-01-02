"""Generated from Smithy shape ``com.amazonaws.kinesis#StreamNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.stream_name

StreamNameList: TypeAlias = list["capo_kinesis.types.stream_name.StreamName"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StreamNameList:
    return [item for item in data if item is not None]

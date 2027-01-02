"""Generated from Smithy shape ``com.amazonaws.glue#PrimaryKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.string128

PrimaryKeyList: TypeAlias = list["capo_glue.types.string128.String128"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PrimaryKeyList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> PrimaryKeyList:
    return [item for item in data if item is not None]

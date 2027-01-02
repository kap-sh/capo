"""Generated from Smithy shape ``com.amazonaws.glue#ClassifierNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.name_string

ClassifierNameList: TypeAlias = list["capo_glue.types.name_string.NameString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClassifierNameList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ClassifierNameList:
    return [item for item in data if item is not None]

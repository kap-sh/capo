"""Generated from Smithy shape ``com.amazonaws.apprunner#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apprunner.types.string

StringList: TypeAlias = list["capo_apprunner.types.string.String"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StringList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> StringList:
    return [item for item in data if item is not None]

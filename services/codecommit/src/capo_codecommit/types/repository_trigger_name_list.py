"""Generated from Smithy shape ``com.amazonaws.codecommit#RepositoryTriggerNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.repository_trigger_name

RepositoryTriggerNameList: TypeAlias = list[
    "capo_codecommit.types.repository_trigger_name.RepositoryTriggerName"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RepositoryTriggerNameList:
    return [item for item in data if item is not None]

"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ExcludeManagementEventSources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.string

ExcludeManagementEventSources: TypeAlias = list["capo_cloudtrail.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExcludeManagementEventSources) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ExcludeManagementEventSources:
    return [item for item in data if item is not None]

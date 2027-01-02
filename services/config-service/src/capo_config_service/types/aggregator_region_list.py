"""Generated from Smithy shape ``com.amazonaws.configservice#AggregatorRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.string

AggregatorRegionList: TypeAlias = list["capo_config_service.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AggregatorRegionList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AggregatorRegionList:
    return [item for item in data if item is not None]

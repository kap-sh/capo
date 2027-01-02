"""Generated from Smithy shape ``com.amazonaws.configservice#ResourceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.resource_type

ResourceTypeList: TypeAlias = list[
    "capo_config_service.types.resource_type.ResourceType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceTypeList) -> list:
    import capo_config_service.types.resource_type

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.resource_type._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ResourceTypeList:
    import capo_config_service.types.resource_type

    out: ResourceTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.resource_type._deserialize_aws_json_1_1(item)
        )
    return out

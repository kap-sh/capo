"""Generated from Smithy shape ``com.amazonaws.configservice#ResourceTypesScope``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.string_with_char_limit256

ResourceTypesScope: TypeAlias = list[
    "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceTypesScope) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ResourceTypesScope:
    return [item for item in data if item is not None]

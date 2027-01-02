"""Generated from Smithy shape ``com.amazonaws.configservice#ServicePrincipals``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.string_with_char_limit128

ServicePrincipals: TypeAlias = list[
    "capo_config_service.types.string_with_char_limit128.StringWithCharLimit128"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServicePrincipals) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ServicePrincipals:
    return [item for item in data if item is not None]

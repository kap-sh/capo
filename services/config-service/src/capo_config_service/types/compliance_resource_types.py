"""Generated from Smithy shape ``com.amazonaws.configservice#ComplianceResourceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.string_with_char_limit256

ComplianceResourceTypes: TypeAlias = list[
    "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComplianceResourceTypes) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ComplianceResourceTypes:
    return [item for item in data if item is not None]

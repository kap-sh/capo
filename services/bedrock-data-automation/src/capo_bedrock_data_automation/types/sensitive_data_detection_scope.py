"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#SensitiveDataDetectionScope``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.sensitive_data_detection_scope_type

SensitiveDataDetectionScope: TypeAlias = list[
    "capo_bedrock_data_automation.types.sensitive_data_detection_scope_type.SensitiveDataDetectionScopeType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SensitiveDataDetectionScope) -> list:
    import capo_bedrock_data_automation.types.sensitive_data_detection_scope_type

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_data_automation.types.sensitive_data_detection_scope_type._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> SensitiveDataDetectionScope:
    import capo_bedrock_data_automation.types.sensitive_data_detection_scope_type

    out: SensitiveDataDetectionScope = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_data_automation.types.sensitive_data_detection_scope_type._deserialize_json(
                item
            )
        )
    return out

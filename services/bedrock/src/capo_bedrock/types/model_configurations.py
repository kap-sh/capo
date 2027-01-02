"""Generated from Smithy shape ``com.amazonaws.bedrock#ModelConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.model_configuration

ModelConfigurations: TypeAlias = list[
    "capo_bedrock.types.model_configuration.ModelConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ModelConfigurations) -> list:
    import capo_bedrock.types.model_configuration

    out: list = []
    for item in value:
        out.append(capo_bedrock.types.model_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ModelConfigurations:
    import capo_bedrock.types.model_configuration

    out: ModelConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.model_configuration._deserialize_json(item))
    return out

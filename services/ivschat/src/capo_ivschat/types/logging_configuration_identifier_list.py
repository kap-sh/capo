"""Generated from Smithy shape ``com.amazonaws.ivschat#LoggingConfigurationIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivschat.types.logging_configuration_identifier

LoggingConfigurationIdentifierList: TypeAlias = list[
    "capo_ivschat.types.logging_configuration_identifier.LoggingConfigurationIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LoggingConfigurationIdentifierList) -> list:
    return list(value)


def _deserialize_json(data: list) -> LoggingConfigurationIdentifierList:
    return [item for item in data if item is not None]

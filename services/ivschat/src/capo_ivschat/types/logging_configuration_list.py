"""Generated from Smithy shape ``com.amazonaws.ivschat#LoggingConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivschat.types.logging_configuration_summary

LoggingConfigurationList: TypeAlias = list[
    "capo_ivschat.types.logging_configuration_summary.LoggingConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LoggingConfigurationList:
    import capo_ivschat.types.logging_configuration_summary

    out: LoggingConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ivschat.types.logging_configuration_summary._deserialize_json(item)
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.iotwireless#NetworkAnalyzerConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.network_analyzer_configurations

NetworkAnalyzerConfigurationList: TypeAlias = list[
    "capo_iot_wireless.types.network_analyzer_configurations.NetworkAnalyzerConfigurations"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkAnalyzerConfigurationList:
    import capo_iot_wireless.types.network_analyzer_configurations

    out: NetworkAnalyzerConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.network_analyzer_configurations._deserialize_json(
                item
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetNetworkAnalyzerConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.network_analyzer_configuration_name


class GetNetworkAnalyzerConfigurationRequest(TypedDict, closed=True):
    configuration_name: "capo_iot_wireless.types.network_analyzer_configuration_name.NetworkAnalyzerConfigurationName"


# --- restJson1 ser/de ---
def _serialize_json(value: GetNetworkAnalyzerConfigurationRequest) -> dict:
    out: dict = {}
    return out

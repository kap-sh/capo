"""Generated from Smithy shape ``com.amazonaws.configservice#StartConfigurationRecorderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.recorder_name


class StartConfigurationRecorderRequest(TypedDict, closed=True):
    configuration_recorder_name: "capo_config_service.types.recorder_name.RecorderName"
    """<p>The name of the customer managed configuration recorder that you want to start.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartConfigurationRecorderRequest) -> dict:
    out: dict = {}
    out["ConfigurationRecorderName"] = value["configuration_recorder_name"]
    return out

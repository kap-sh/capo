"""Generated from Smithy shape ``com.amazonaws.ivs#GetRecordingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.recording_configuration_arn


class GetRecordingConfigurationRequest(TypedDict, closed=True):
    arn: "capo_ivs.types.recording_configuration_arn.RecordingConfigurationArn"
    """<p>ARN of the recording configuration to be retrieved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetRecordingConfigurationRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out

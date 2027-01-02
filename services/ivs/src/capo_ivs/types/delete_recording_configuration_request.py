"""Generated from Smithy shape ``com.amazonaws.ivs#DeleteRecordingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.recording_configuration_arn


class DeleteRecordingConfigurationRequest(TypedDict, closed=True):
    arn: "capo_ivs.types.recording_configuration_arn.RecordingConfigurationArn"
    """<p>ARN of the recording configuration to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRecordingConfigurationRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out

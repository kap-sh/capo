"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#UpdateStageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.auto_participant_recording_configuration
    import capo_ivs_realtime.types.stage_arn
    import capo_ivs_realtime.types.stage_name


class UpdateStageRequest(TypedDict, closed=True):
    arn: "capo_ivs_realtime.types.stage_arn.StageArn"
    """<p>ARN of the stage to be updated.</p>"""
    name: NotRequired["capo_ivs_realtime.types.stage_name.StageName"]
    """<p>Name of the stage to be updated.</p>"""
    auto_participant_recording_configuration: NotRequired[
        "capo_ivs_realtime.types.auto_participant_recording_configuration.AutoParticipantRecordingConfiguration"
    ]
    """<p>Configuration object for individual participant recording, to attach to the stage. Note that this cannot be updated while recording is active.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateStageRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    if "name" in value:
        out["name"] = value["name"]
    if "auto_participant_recording_configuration" in value:
        import capo_ivs_realtime.types.auto_participant_recording_configuration

        out["autoParticipantRecordingConfiguration"] = (
            capo_ivs_realtime.types.auto_participant_recording_configuration._serialize_json(
                value["auto_participant_recording_configuration"]
            )
        )
    return out

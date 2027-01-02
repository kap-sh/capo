"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#Stage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.auto_participant_recording_configuration
    import capo_ivs_realtime.types.stage_arn
    import capo_ivs_realtime.types.stage_endpoints
    import capo_ivs_realtime.types.stage_name
    import capo_ivs_realtime.types.stage_session_id
    import capo_ivs_realtime.types.tags


class Stage(TypedDict, closed=True):
    arn: "capo_ivs_realtime.types.stage_arn.StageArn"
    """<p>Stage ARN.</p>"""
    name: NotRequired["capo_ivs_realtime.types.stage_name.StageName"]
    """<p>Stage name.</p>"""
    active_session_id: NotRequired[
        "capo_ivs_realtime.types.stage_session_id.StageSessionId"
    ]
    """<p>ID of the active session within the stage.</p>"""
    tags: NotRequired["capo_ivs_realtime.types.tags.Tags"]
    """<p>Tags attached to the resource. Array of maps, each of the form <code>string:string (key:value)</code>. See <a href="https://docs.aws.amazon.com/tag-editor/latest/userguide/best-practices-and-strats.html">Best practices and strategies</a> in <i>Tagging AWS Resources and Tag Editor</i> for details, including restrictions that apply to tags and "Tag naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there.</p>"""
    auto_participant_recording_configuration: NotRequired[
        "capo_ivs_realtime.types.auto_participant_recording_configuration.AutoParticipantRecordingConfiguration"
    ]
    """<p>Configuration object for individual participant recording, attached to the stage.</p>"""
    endpoints: NotRequired["capo_ivs_realtime.types.stage_endpoints.StageEndpoints"]
    """<p>Summary information about various endpoints for a stage.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Stage:
    out: Stage = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("activeSessionId") is not None:
        out["active_session_id"] = data["activeSessionId"]
    if data.get("tags") is not None:
        import capo_ivs_realtime.types.tags

        out["tags"] = capo_ivs_realtime.types.tags._deserialize_json(data["tags"])
    if data.get("autoParticipantRecordingConfiguration") is not None:
        import capo_ivs_realtime.types.auto_participant_recording_configuration

        out["auto_participant_recording_configuration"] = (
            capo_ivs_realtime.types.auto_participant_recording_configuration._deserialize_json(
                data["autoParticipantRecordingConfiguration"]
            )
        )
    if data.get("endpoints") is not None:
        import capo_ivs_realtime.types.stage_endpoints

        out["endpoints"] = capo_ivs_realtime.types.stage_endpoints._deserialize_json(
            data["endpoints"]
        )
    return out

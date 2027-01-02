"""Generated from Smithy shape ``com.amazonaws.ivs#GetRecordingConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.recording_configuration


class GetRecordingConfigurationResponse(TypedDict, closed=True):
    recording_configuration: NotRequired[
        "capo_ivs.types.recording_configuration.RecordingConfiguration"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRecordingConfigurationResponse:
    out: GetRecordingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("recordingConfiguration") is not None:
        import capo_ivs.types.recording_configuration

        out["recording_configuration"] = (
            capo_ivs.types.recording_configuration._deserialize_json(
                data["recordingConfiguration"]
            )
        )
    return out

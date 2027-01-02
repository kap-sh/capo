"""Generated from Smithy shape ``com.amazonaws.ssmguiconnect#UpdateConnectionRecordingPreferencesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_guiconnect.types.client_token
    import capo_ssm_guiconnect.types.connection_recording_preferences


class UpdateConnectionRecordingPreferencesResponse(TypedDict, closed=True):
    client_token: NotRequired["capo_ssm_guiconnect.types.client_token.ClientToken"]
    """<p>Service-provided idempotency token.</p>"""
    connection_recording_preferences: NotRequired[
        "capo_ssm_guiconnect.types.connection_recording_preferences.ConnectionRecordingPreferences"
    ]
    """<p>The set of preferences used for recording RDP connections in the requesting Amazon Web Services account and Amazon Web Services Region. This includes details such as which S3 bucket recordings are stored in.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateConnectionRecordingPreferencesResponse:
    out: UpdateConnectionRecordingPreferencesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("ConnectionRecordingPreferences") is not None:
        import capo_ssm_guiconnect.types.connection_recording_preferences

        out["connection_recording_preferences"] = (
            capo_ssm_guiconnect.types.connection_recording_preferences._deserialize_json(
                data["ConnectionRecordingPreferences"]
            )
        )
    return out

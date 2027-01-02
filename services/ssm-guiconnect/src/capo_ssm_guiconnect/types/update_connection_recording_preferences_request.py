"""Generated from Smithy shape ``com.amazonaws.ssmguiconnect#UpdateConnectionRecordingPreferencesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_guiconnect.types.client_token
    import capo_ssm_guiconnect.types.connection_recording_preferences


class UpdateConnectionRecordingPreferencesRequest(TypedDict, closed=True):
    connection_recording_preferences: "capo_ssm_guiconnect.types.connection_recording_preferences.ConnectionRecordingPreferences"
    """<p>The set of preferences used for recording RDP connections in the requesting Amazon Web Services account and Amazon Web Services Region. This includes details such as which S3 bucket recordings are stored in.</p>"""
    client_token: NotRequired["capo_ssm_guiconnect.types.client_token.ClientToken"]
    """<p>User-provided idempotency token.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateConnectionRecordingPreferencesRequest) -> dict:
    out: dict = {}
    import capo_ssm_guiconnect.types.connection_recording_preferences

    out["ConnectionRecordingPreferences"] = (
        capo_ssm_guiconnect.types.connection_recording_preferences._serialize_json(
            value["connection_recording_preferences"]
        )
    )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out

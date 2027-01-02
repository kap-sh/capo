"""Generated from Smithy shape ``com.amazonaws.rekognition#StreamProcessorSettingsForUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.connected_home_settings_for_update


class StreamProcessorSettingsForUpdate(TypedDict, closed=True):
    connected_home_for_update: NotRequired[
        "capo_rekognition.types.connected_home_settings_for_update.ConnectedHomeSettingsForUpdate"
    ]
    """<p> The label detection settings you want to use for your stream processor. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StreamProcessorSettingsForUpdate) -> dict:
    out: dict = {}
    if "connected_home_for_update" in value:
        import capo_rekognition.types.connected_home_settings_for_update

        out["ConnectedHomeForUpdate"] = (
            capo_rekognition.types.connected_home_settings_for_update._serialize_aws_json_1_1(
                value["connected_home_for_update"]
            )
        )
    return out

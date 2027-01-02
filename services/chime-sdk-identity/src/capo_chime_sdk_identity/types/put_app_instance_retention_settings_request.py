"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#PutAppInstanceRetentionSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.app_instance_retention_settings
    import capo_chime_sdk_identity.types.chime_arn


class PutAppInstanceRetentionSettingsRequest(TypedDict, closed=True):
    app_instance_arn: "capo_chime_sdk_identity.types.chime_arn.ChimeArn"
    """<p>The ARN of the <code>AppInstance</code>.</p>"""
    app_instance_retention_settings: "capo_chime_sdk_identity.types.app_instance_retention_settings.AppInstanceRetentionSettings"
    """<p>The time in days to retain data. Data type: number.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutAppInstanceRetentionSettingsRequest) -> dict:
    out: dict = {}
    import capo_chime_sdk_identity.types.app_instance_retention_settings

    out["AppInstanceRetentionSettings"] = (
        capo_chime_sdk_identity.types.app_instance_retention_settings._serialize_json(
            value["app_instance_retention_settings"]
        )
    )
    return out

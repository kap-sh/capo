"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#PutAppInstanceRetentionSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.app_instance_retention_settings
    import capo_chime_sdk_identity.types.timestamp


class PutAppInstanceRetentionSettingsResponse(TypedDict, closed=True):
    app_instance_retention_settings: NotRequired[
        "capo_chime_sdk_identity.types.app_instance_retention_settings.AppInstanceRetentionSettings"
    ]
    """<p>The time in days to retain data. Data type: number.</p>"""
    initiate_deletion_timestamp: NotRequired[
        "capo_chime_sdk_identity.types.timestamp.Timestamp"
    ]
    """<p>The time at which the API deletes data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutAppInstanceRetentionSettingsResponse:
    out: PutAppInstanceRetentionSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppInstanceRetentionSettings") is not None:
        import capo_chime_sdk_identity.types.app_instance_retention_settings

        out["app_instance_retention_settings"] = (
            capo_chime_sdk_identity.types.app_instance_retention_settings._deserialize_json(
                data["AppInstanceRetentionSettings"]
            )
        )
    if data.get("InitiateDeletionTimestamp") is not None:
        import capo_chime_sdk_identity.types.timestamp

        out["initiate_deletion_timestamp"] = (
            capo_chime_sdk_identity.types.timestamp._deserialize_json(
                data["InitiateDeletionTimestamp"]
            )
        )
    return out

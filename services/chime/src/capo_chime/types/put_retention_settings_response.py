"""Generated from Smithy shape ``com.amazonaws.chime#PutRetentionSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.iso8601_timestamp
    import capo_chime.types.retention_settings


class PutRetentionSettingsResponse(TypedDict, closed=True):
    retention_settings: NotRequired[
        "capo_chime.types.retention_settings.RetentionSettings"
    ]
    """<p>The retention settings.</p>"""
    initiate_deletion_timestamp: NotRequired[
        "capo_chime.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The timestamp representing the time at which the specified items are permanently deleted, in ISO 8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutRetentionSettingsResponse:
    out: PutRetentionSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("RetentionSettings") is not None:
        import capo_chime.types.retention_settings

        out["retention_settings"] = (
            capo_chime.types.retention_settings._deserialize_json(
                data["RetentionSettings"]
            )
        )
    if data.get("InitiateDeletionTimestamp") is not None:
        import capo_chime.types.iso8601_timestamp

        out["initiate_deletion_timestamp"] = (
            capo_chime.types.iso8601_timestamp._deserialize_json(
                data["InitiateDeletionTimestamp"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#ParticipantThumbnailConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.thumbnail_interval_seconds
    import capo_ivs_realtime.types.thumbnail_recording_mode
    import capo_ivs_realtime.types.thumbnail_storage_type_list


class ParticipantThumbnailConfiguration(TypedDict, closed=True):
    target_interval_seconds: NotRequired[
        "capo_ivs_realtime.types.thumbnail_interval_seconds.ThumbnailIntervalSeconds"
    ]
    """<p>The targeted thumbnail-generation interval in seconds. This is configurable only if <code>recordingMode</code> is <code>INTERVAL</code>. Default: 60.</p>"""
    storage: NotRequired[
        "capo_ivs_realtime.types.thumbnail_storage_type_list.ThumbnailStorageTypeList"
    ]
    """<p>Indicates the format in which thumbnails are recorded. <code>SEQUENTIAL</code> records all generated thumbnails in a serial manner, to the media/thumbnails/high directory. <code>LATEST</code> saves the latest thumbnail in media/latest_thumbnail/high/thumb.jpg and overwrites it at the interval specified by <code>targetIntervalSeconds</code>. You can enable both <code>SEQUENTIAL</code> and <code>LATEST</code>. Default: <code>SEQUENTIAL</code>.</p>"""
    recording_mode: NotRequired[
        "capo_ivs_realtime.types.thumbnail_recording_mode.ThumbnailRecordingMode"
    ]
    """<p>Thumbnail recording mode. Default: <code>DISABLED</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ParticipantThumbnailConfiguration) -> dict:
    out: dict = {}
    if "target_interval_seconds" in value:
        out["targetIntervalSeconds"] = value["target_interval_seconds"]
    if "storage" in value:
        import capo_ivs_realtime.types.thumbnail_storage_type_list

        out["storage"] = (
            capo_ivs_realtime.types.thumbnail_storage_type_list._serialize_json(
                value["storage"]
            )
        )
    if "recording_mode" in value:
        import capo_ivs_realtime.types.thumbnail_recording_mode

        out["recordingMode"] = (
            capo_ivs_realtime.types.thumbnail_recording_mode._serialize_json(
                value["recording_mode"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ParticipantThumbnailConfiguration:
    out: ParticipantThumbnailConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("targetIntervalSeconds") is not None:
        out["target_interval_seconds"] = data["targetIntervalSeconds"]
    if data.get("storage") is not None:
        import capo_ivs_realtime.types.thumbnail_storage_type_list

        out["storage"] = (
            capo_ivs_realtime.types.thumbnail_storage_type_list._deserialize_json(
                data["storage"]
            )
        )
    if data.get("recordingMode") is not None:
        import capo_ivs_realtime.types.thumbnail_recording_mode

        out["recording_mode"] = (
            capo_ivs_realtime.types.thumbnail_recording_mode._deserialize_json(
                data["recordingMode"]
            )
        )
    return out
